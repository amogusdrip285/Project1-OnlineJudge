"""All SQL the judge runs. It only touches submissions and submission_results (§4.3)."""

import logging
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import psycopg

from judge.verdict import SubmissionVerdict, TestOutcome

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


@dataclass(frozen=True)
class Job:
    id: int
    problem_id: int
    language: str
    source_code: str
    max_points: int


@dataclass(frozen=True)
class CaseRow:
    testcase_id: int
    input_path: str
    output_path: str


@dataclass(frozen=True)
class ProblemInfo:
    time_limit_ms: int
    memory_limit_mb: int
    cases: list[CaseRow]


def connect_when_ready(
    url: str, *, stop: Callable[[], bool] = lambda: False, retry_seconds: float = 2.0
) -> psycopg.Connection | None:
    """Connect and wait until the backend's migrations created the tables (judge never does)."""
    while not stop():
        conn = None
        try:
            conn = psycopg.connect(url, autocommit=True)
            conn.execute("SELECT 1 FROM submissions LIMIT 0")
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


def claim_job(conn: psycopg.Connection) -> Job | None:
    row = conn.execute(CLAIM_SQL).fetchone()
    return Job(*row) if row else None


def load_problem(conn: psycopg.Connection, problem_id: int) -> ProblemInfo:
    row = conn.execute(
        "SELECT time_limit_ms, memory_limit_mb FROM problems WHERE id = %s", (problem_id,)
    ).fetchone()
    if row is None:
        raise LookupError(f"problem {problem_id} not found")
    cases = conn.execute(
        "SELECT id, input_path, output_path FROM testcases"
        " WHERE problem_id = %s ORDER BY order_index",
        (problem_id,),
    ).fetchall()
    return ProblemInfo(row[0], row[1], [CaseRow(*c) for c in cases])


class JobLostError(Exception):
    """The submission is no longer JUDGING (stale recovery gave it to another worker)."""


def save_verdict(
    conn: psycopg.Connection,
    submission_id: int,
    verdict: SubmissionVerdict,
    outcomes: Sequence[TestOutcome],
) -> None:
    """Write per-test rows and the final submission update in ONE transaction (§7.1).

    The update only applies while the row is still JUDGING. If 0 rows match, the whole
    transaction is rolled back and JobLostError is raised (WEEK2_PLAN §3.3).
    """
    with conn.transaction():
        conn.execute("DELETE FROM submission_results WHERE submission_id = %s", (submission_id,))
        if outcomes:
            with conn.cursor() as cur:
                cur.executemany(
                    "INSERT INTO submission_results"
                    " (submission_id, testcase_id, verdict, time_ms, memory_kb)"
                    " VALUES (%s, %s, %s, %s, %s)",
                    [
                        (submission_id, o.testcase_id, o.verdict, o.time_ms, o.memory_kb)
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
