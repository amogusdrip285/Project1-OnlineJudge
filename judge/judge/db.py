"""All SQL the judge runs: submissions, test_runs, and plagiarism_jobs (§4.3, FEATURES §3)."""

import logging
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import psycopg

from judge.plagiarism import PlagiarismPairResult, SubmissionSnippet
from judge.verdict import SubmissionVerdict, TestOutcome, TestRunOutcome

log = logging.getLogger("judge.db")

# Exact claim query from MASTER_PLAN §7.1.
CLAIM_SQL = """
UPDATE submissions
SET status = 'JUDGING', judging_started_at = now()
WHERE id = (
  SELECT id FROM submissions
  WHERE status = 'PENDING'
  ORDER BY id
  FOR UPDATE SKIP LOCKED
  LIMIT 1
)
RETURNING id, problem_id, language, source_code, max_points
"""

STALE_SQL = """
UPDATE submissions
SET status = 'PENDING', judging_started_at = NULL
WHERE status = 'JUDGING'
  AND judging_started_at < now() - make_interval(secs => %s)
"""

# F2 custom-input test runs: same SKIP LOCKED + stale-recovery pattern (FEATURES §3).
CLAIM_RUN_SQL = """
UPDATE test_runs
SET status = 'JUDGING', judging_started_at = now()
WHERE id = (
  SELECT id FROM test_runs
  WHERE status = 'PENDING'
  ORDER BY id
  FOR UPDATE SKIP LOCKED
  LIMIT 1
)
RETURNING id, problem_id, language, source_code, input
"""

STALE_RUN_SQL = """
UPDATE test_runs
SET status = 'PENDING', judging_started_at = NULL
WHERE status = 'JUDGING'
  AND judging_started_at < now() - make_interval(secs => %s)
"""

# F11 plagiarism jobs: status uses RUNNING + started_at (FEATURES §3).
CLAIM_PLAGIARISM_SQL = """
UPDATE plagiarism_jobs
SET status = 'RUNNING', started_at = now()
WHERE id = (
  SELECT id FROM plagiarism_jobs
  WHERE status = 'PENDING'
  ORDER BY id
  FOR UPDATE SKIP LOCKED
  LIMIT 1
)
RETURNING id, contest_id, problem_id
"""

STALE_PLAGIARISM_SQL = """
UPDATE plagiarism_jobs
SET status = 'PENDING', started_at = NULL
WHERE status = 'RUNNING'
  AND started_at < now() - make_interval(secs => %s)
"""

BEST_SUBMISSIONS_SQL = """
SELECT DISTINCT ON (s.user_id) s.id, s.user_id, s.language, s.source_code
FROM submissions s
JOIN users u ON u.id = s.user_id
WHERE s.contest_id = %s
  AND s.problem_id = %s
  AND u.role = 'student'
ORDER BY s.user_id, s.score DESC, s.id DESC
"""


@dataclass(frozen=True)
class Job:
    id: int
    problem_id: int
    language: str
    source_code: str
    max_points: int


@dataclass(frozen=True)
class TestRunJob:
    __test__ = False  # name starts with "Test" but this is not a pytest class

    id: int
    problem_id: int
    language: str
    source_code: str
    input: str


@dataclass(frozen=True)
class PlagiarismJobRow:
    id: int
    contest_id: int
    problem_id: int


@dataclass(frozen=True)
class CaseRow:
    testcase_id: int
    input_path: str
    output_path: str
    is_sample: bool = False


@dataclass(frozen=True)
class ProblemInfo:
    time_limit_ms: int
    memory_limit_mb: int
    cases: list[CaseRow]
    checker_type: str = "exact"
    float_epsilon: float = 1e-6


def connect_when_ready(
    url: str, *, stop: Callable[[], bool] = lambda: False, retry_seconds: float = 2.0
) -> psycopg.Connection | None:
    """Connect and wait until the backend's migrations created the tables (judge never does)."""
    while not stop():
        conn = None
        try:
            conn = psycopg.connect(url, autocommit=True)
            conn.execute("SELECT 1 FROM submissions LIMIT 0")
            conn.execute("SELECT 1 FROM test_runs LIMIT 0")
            conn.execute("SELECT 1 FROM plagiarism_jobs LIMIT 0")
            return conn
        except psycopg.Error as exc:
            log.info("database not ready (%s), retrying", type(exc).__name__)
            if conn is not None:
                conn.close()
            time.sleep(retry_seconds)
    return None


def recover_stale(conn: psycopg.Connection, stale_after_seconds: int) -> int:
    cur = conn.execute(STALE_SQL, (stale_after_seconds,))
    return cur.rowcount


def recover_stale_test_runs(conn: psycopg.Connection, stale_after_seconds: int) -> int:
    cur = conn.execute(STALE_RUN_SQL, (stale_after_seconds,))
    return cur.rowcount


def recover_stale_plagiarism_jobs(conn: psycopg.Connection, stale_after_seconds: int) -> int:
    cur = conn.execute(STALE_PLAGIARISM_SQL, (stale_after_seconds,))
    return cur.rowcount


def claim_job(conn: psycopg.Connection) -> Job | None:
    row = conn.execute(CLAIM_SQL).fetchone()
    return Job(*row) if row else None


def claim_test_run(conn: psycopg.Connection) -> TestRunJob | None:
    row = conn.execute(CLAIM_RUN_SQL).fetchone()
    return TestRunJob(*row) if row else None


def claim_plagiarism_job(conn: psycopg.Connection) -> PlagiarismJobRow | None:
    row = conn.execute(CLAIM_PLAGIARISM_SQL).fetchone()
    return PlagiarismJobRow(*row) if row else None


def load_problem_limits(conn: psycopg.Connection, problem_id: int) -> tuple[int, int]:
    row = conn.execute(
        "SELECT time_limit_ms, memory_limit_mb FROM problems WHERE id = %s", (problem_id,)
    ).fetchone()
    if row is None:
        raise LookupError(f"problem {problem_id} not found")
    return row[0], row[1]


def load_problem(conn: psycopg.Connection, problem_id: int) -> ProblemInfo:
    row = conn.execute(
        "SELECT time_limit_ms, memory_limit_mb, checker_type, float_epsilon"
        " FROM problems WHERE id = %s",
        (problem_id,),
    ).fetchone()
    if row is None:
        raise LookupError(f"problem {problem_id} not found")
    cases = conn.execute(
        "SELECT id, input_path, output_path, is_sample FROM testcases"
        " WHERE problem_id = %s ORDER BY order_index",
        (problem_id,),
    ).fetchall()
    return ProblemInfo(row[0], row[1], [CaseRow(*c) for c in cases], row[2], float(row[3]))


def load_best_submissions(
    conn: psycopg.Connection, contest_id: int, problem_id: int
) -> list[SubmissionSnippet]:
    """F11: for each student, take their best-scoring submission (newest on a tie)."""
    rows = conn.execute(BEST_SUBMISSIONS_SQL, (contest_id, problem_id)).fetchall()
    return [SubmissionSnippet(*row) for row in rows]


class JobLostError(Exception):
    """The job is no longer in progress (stale recovery gave it to another worker)."""


def save_verdict(
    conn: psycopg.Connection,
    submission_id: int,
    verdict: SubmissionVerdict,
    outcomes: Sequence[TestOutcome],
) -> None:
    """Write per-test rows (with F10 sample output_preview) and submission update atomically."""
    with conn.transaction():
        conn.execute("DELETE FROM submission_results WHERE submission_id = %s", (submission_id,))
        if outcomes:
            with conn.cursor() as cur:
                cur.executemany(
                    "INSERT INTO submission_results"
                    " (submission_id, testcase_id, verdict, time_ms, memory_kb, output_preview)"
                    " VALUES (%s, %s, %s, %s, %s, %s)",
                    [
                        (
                            submission_id,
                            o.testcase_id,
                            o.verdict,
                            o.time_ms,
                            o.memory_kb,
                            o.output_preview,
                        )
                        for o in outcomes
                    ],
                )
        cur = conn.execute(
            "UPDATE submissions SET status = %s, score = %s, tests_passed = %s,"
            " tests_total = %s, time_ms = %s, memory_kb = %s, compile_output = %s,"
            " judged_at = now() WHERE id = %s AND status = 'JUDGING'",
            (
                verdict.status,
                verdict.score,
                verdict.tests_passed,
                verdict.tests_total,
                verdict.time_ms,
                verdict.memory_kb,
                verdict.compile_output,
                submission_id,
            ),
        )
        if cur.rowcount == 0:
            raise JobLostError(f"submission {submission_id} is no longer JUDGING")


def save_test_run(
    conn: psycopg.Connection,
    run_id: int,
    outcome: TestRunOutcome,
) -> None:
    """Persist the final result of an F2 custom-input run while it is still JUDGING."""
    cur = conn.execute(
        "UPDATE test_runs SET status = %s, verdict = %s, stdout = %s, stderr = %s,"
        " compile_output = %s, time_ms = %s, memory_kb = %s, finished_at = now()"
        " WHERE id = %s AND status = 'JUDGING'",
        (
            outcome.status,
            outcome.verdict,
            outcome.stdout,
            outcome.stderr,
            outcome.compile_output,
            outcome.time_ms,
            outcome.memory_kb,
            run_id,
        ),
    )
    if cur.rowcount == 0:
        raise JobLostError(f"test_run {run_id} is no longer JUDGING")


def save_plagiarism_result(
    conn: psycopg.Connection,
    job_id: int,
    pairs: Sequence[PlagiarismPairResult],
) -> None:
    """Write plagiarism pairs and mark the job DONE in ONE transaction while still RUNNING."""
    with conn.transaction():
        conn.execute("DELETE FROM plagiarism_pairs WHERE job_id = %s", (job_id,))
        if pairs:
            with conn.cursor() as cur:
                cur.executemany(
                    "INSERT INTO plagiarism_pairs (job_id, submission_a, submission_b, similarity)"
                    " VALUES (%s, %s, %s, %s)",
                    [(job_id, p.submission_a, p.submission_b, p.similarity) for p in pairs],
                )
        cur = conn.execute(
            "UPDATE plagiarism_jobs SET status = 'DONE', error = NULL, finished_at = now()"
            " WHERE id = %s AND status = 'RUNNING'",
            (job_id,),
        )
        if cur.rowcount == 0:
            raise JobLostError(f"plagiarism_job {job_id} is no longer RUNNING")


def save_plagiarism_error(conn: psycopg.Connection, job_id: int, error_message: str) -> None:
    """Mark a plagiarism job FAILED while still RUNNING."""
    cur = conn.execute(
        "UPDATE plagiarism_jobs SET status = 'FAILED', error = %s, finished_at = now()"
        " WHERE id = %s AND status = 'RUNNING'",
        (error_message, job_id),
    )
    if cur.rowcount == 0:
        raise JobLostError(f"plagiarism_job {job_id} is no longer RUNNING")
