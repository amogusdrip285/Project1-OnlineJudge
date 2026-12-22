"""DB tests for the judge (claim, stale recovery, F2 runs, F9/F10/F11, F16 multi-worker load).

Needs a Postgres database with the backend's migrations applied (WEEK2_PLAN D11). Every table is
TRUNCATED, so never point this at a real database. Skipped without TEST_DATABASE_URL.

    cd backend && DATABASE_URL=$TEST_DATABASE_URL uv run alembic upgrade head
    cd judge && TEST_DATABASE_URL=... uv run pytest tests/test_db.py
"""

import os
import shutil
import threading
from pathlib import Path

import pytest

TEST_DATABASE_URL = os.environ.get("TEST_DATABASE_URL")
if not TEST_DATABASE_URL:
    pytest.skip("TEST_DATABASE_URL not set", allow_module_level=True)

import psycopg  # noqa: E402

from judge import db, worker  # noqa: E402
from judge.config import JudgeSettings  # noqa: E402
from judge.languages import load_languages  # noqa: E402
from judge.plagiarism import PlagiarismPairResult  # noqa: E402
from judge.verdict import TestOutcome, aggregate_submission, make_run_outcome  # noqa: E402

CAN_RUN_CODE = shutil.which("python3") is not None and os.name == "posix"


@pytest.fixture
def conn():
    connection = psycopg.connect(TEST_DATABASE_URL, autocommit=True)
    connection.execute(
        "TRUNCATE plagiarism_pairs, plagiarism_jobs, submission_results, submissions, test_runs,"
        " testcases, contest_problems, problems, contests, users RESTART IDENTITY CASCADE"
    )
    yield connection
    connection.close()


@pytest.fixture
def problem(conn, tmp_path):
    """User 1, contest 1, problem 1 (A+B) with 2 testcases on disk under tmp_path/problems."""
    conn.execute(
        "INSERT INTO users (username, password_hash, full_name, role)"
        " VALUES ('s1', 'x', 'Student', 'student')"
    )
    conn.execute("INSERT INTO contests (code, title) VALUES ('c1', 'Contest')")
    conn.execute(
        "INSERT INTO problems (code, title, statement_md, level, time_limit_ms, memory_limit_mb)"
        " VALUES ('P1', 'A+B', '', 'easy', 1000, 256)"
    )
    conn.execute(
        "INSERT INTO contest_problems (contest_id, problem_id, max_points, order_index)"
        " VALUES (1, 1, 100, 1)"
    )
    tests = tmp_path / "problems" / "1" / "tests"
    tests.mkdir(parents=True)
    for i, (inp, out) in enumerate([("1 2\n", "3\n"), ("-4 4\n", "0\n")], start=1):
        (tests / f"{i}.in").write_text(inp)
        (tests / f"{i}.out").write_text(out)
        conn.execute(
            "INSERT INTO testcases (problem_id, order_index, input_path, output_path, is_sample)"
            " VALUES (1, %s, %s, %s, %s)",
            (i, f"1/tests/{i}.in", f"1/tests/{i}.out", i == 1),
        )
    return tmp_path / "problems"


def add_user(conn, username: str, role: str = "student") -> int:
    return conn.execute(
        "INSERT INTO users (username, password_hash, full_name, role)"
        " VALUES (%s, 'x', %s, %s) RETURNING id",
        (username, username, role),
    ).fetchone()[0]


def submit(
    conn,
    source="print(sum(map(int, input().split())))",
    language="python3",
    *,
    user_id: int = 1,
    status: str = "PENDING",
    score: int = 0,
) -> int:
    row = conn.execute(
        "INSERT INTO submissions (user_id, contest_id, problem_id, language, source_code,"
        " max_points, status, score) VALUES (%s, 1, 1, %s, %s, 100, %s, %s) RETURNING id",
        (user_id, language, source, status, score),
    ).fetchone()
    return row[0]


def queue_run(
    conn,
    source="print(sum(map(int, input().split())))",
    custom_input="3 5\n",
    language="python3",
) -> int:
    row = conn.execute(
        "INSERT INTO test_runs (user_id, problem_id, language, source_code, input)"
        " VALUES (1, 1, %s, %s, %s) RETURNING id",
        (language, source, custom_input),
    ).fetchone()
    return row[0]


def queue_plagiarism(conn, contest_id: int = 1, problem_id: int = 1) -> int:
    row = conn.execute(
        "INSERT INTO plagiarism_jobs (contest_id, problem_id, status)"
        " VALUES (%s, %s, 'PENDING') RETURNING id",
        (contest_id, problem_id),
    ).fetchone()
    return row[0]


def status_of(conn, submission_id):
    return conn.execute(
        "SELECT status, score, tests_passed, tests_total, judged_at IS NOT NULL"
        " FROM submissions WHERE id = %s",
        (submission_id,),
    ).fetchone()


def run_state(conn, run_id):
    return conn.execute(
        "SELECT status, verdict, stdout, stderr, compile_output, finished_at IS NOT NULL"
        " FROM test_runs WHERE id = %s",
        (run_id,),
    ).fetchone()


def plagiarism_state(conn, job_id):
    return conn.execute(
        "SELECT status, error, finished_at IS NOT NULL FROM plagiarism_jobs WHERE id = %s",
        (job_id,),
    ).fetchone()


def test_claim_takes_oldest_pending(conn, problem):
    first, second = submit(conn), submit(conn)
    job = db.claim_job(conn)
    assert job is not None and job.id == first
    assert (job.problem_id, job.language, job.max_points) == (1, "python3", 100)
    row = conn.execute(
        "SELECT status, judging_started_at IS NOT NULL FROM submissions WHERE id = %s", (first,)
    ).fetchone()
    assert row == ("JUDGING", True)
    assert db.claim_job(conn).id == second
    assert db.claim_job(conn) is None


def test_parallel_claims_never_share_a_job(conn, problem):
    ids = {submit(conn) for _ in range(30)}
    claimed: list[int] = []
    lock = threading.Lock()

    def claim_all():
        with psycopg.connect(TEST_DATABASE_URL, autocommit=True) as c:
            while (job := db.claim_job(c)) is not None:
                with lock:
                    claimed.append(job.id)

    threads = [threading.Thread(target=claim_all) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sorted(claimed) == sorted(ids)  # every job exactly once


def test_recover_stale_resets_only_old_jobs(conn, problem):
    old, recent = submit(conn), submit(conn)
    db.claim_job(conn)
    db.claim_job(conn)
    conn.execute(
        "UPDATE submissions SET judging_started_at = now() - interval '10 minutes' WHERE id = %s",
        (old,),
    )
    assert db.recover_stale(conn, 120) == 1
    assert status_of(conn, old)[0] == "PENDING"
    assert status_of(conn, recent)[0] == "JUDGING"
    assert db.claim_job(conn).id == old  # judged again


def test_save_verdict_writes_everything_including_sample_preview(conn, problem):
    sid = submit(conn)
    db.claim_job(conn)
    outcomes = [
        TestOutcome(1, "AC", 5, 3000, output_preview="3\n"),
        TestOutcome(2, "WA", 7, 3100, output_preview=None),
    ]
    verdict = aggregate_submission(max_points=100, outcomes=outcomes)
    db.save_verdict(conn, sid, verdict, outcomes)
    assert status_of(conn, sid) == ("PARTIAL", 50, 1, 2, True)
    rows = conn.execute(
        "SELECT testcase_id, verdict, time_ms, memory_kb, output_preview FROM submission_results"
        " WHERE submission_id = %s ORDER BY testcase_id",
        (sid,),
    ).fetchall()
    assert rows == [(1, "AC", 5, 3000, "3\n"), (2, "WA", 7, 3100, None)]
    time_ms, memory_kb = conn.execute(
        "SELECT time_ms, memory_kb FROM submissions WHERE id = %s", (sid,)
    ).fetchone()
    assert (time_ms, memory_kb) == (7, 3100)


def test_save_verdict_rolls_back_when_job_was_lost(conn, problem):
    sid = submit(conn)
    db.claim_job(conn)
    conn.execute("UPDATE submissions SET status = 'PENDING' WHERE id = %s", (sid,))  # stale reset
    outcomes = [TestOutcome(1, "AC", 5, 3000)]
    verdict = aggregate_submission(max_points=100, outcomes=outcomes)
    with pytest.raises(db.JobLostError):
        db.save_verdict(conn, sid, verdict, outcomes)
    assert status_of(conn, sid)[0] == "PENDING"
    count = conn.execute(
        "SELECT count(*) FROM submission_results WHERE submission_id = %s", (sid,)
    ).fetchone()[0]
    assert count == 0


def test_load_problem_reads_checker_and_sample_flags(conn, problem):
    conn.execute("UPDATE problems SET checker_type = 'float', float_epsilon = 1e-4 WHERE id = 1")
    info = db.load_problem(conn, 1)
    assert (info.time_limit_ms, info.memory_limit_mb) == (1000, 256)
    assert info.checker_type == "float" and info.float_epsilon == pytest.approx(1e-4)
    assert [(c.input_path, c.is_sample) for c in info.cases] == [
        ("1/tests/1.in", True),
        ("1/tests/2.in", False),
    ]
    with pytest.raises(LookupError):
        db.load_problem(conn, 999)


def _process_next(conn, problems_dir: Path, languages=None):
    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problems_dir))
    job = db.claim_job(conn)
    assert job is not None
    return worker.process_job(
        conn, settings, load_languages() if languages is None else languages, job
    )


def test_unsupported_language_is_se_and_worker_continues(conn, problem):
    sid = submit(conn)
    _process_next(conn, problem, languages={})  # judge knows no language at all
    assert status_of(conn, sid) == ("SE", 0, 0, 0, True)


def test_missing_testcase_file_is_se(conn, problem):
    (problem / "1" / "tests" / "2.out").unlink()
    sid = submit(conn)
    _process_next(conn, problem)
    assert status_of(conn, sid)[:2] == ("SE", 0)


def test_zero_testcases_is_se(conn, problem):
    conn.execute("DELETE FROM testcases")
    sid = submit(conn)
    _process_next(conn, problem)
    assert status_of(conn, sid)[:2] == ("SE", 0)


def test_lost_job_is_discarded(conn, problem):
    sid = submit(conn)
    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problem))
    job = db.claim_job(conn)
    conn.execute("UPDATE submissions SET status = 'PENDING' WHERE id = %s", (sid,))
    assert worker.process_job(conn, settings, {}, job) is None
    assert status_of(conn, sid)[0] == "PENDING"


@pytest.mark.skipif(not CAN_RUN_CODE, reason="needs Linux + python3")
def test_pending_row_is_judged_with_sample_preview(conn, problem):
    ac = submit(conn)
    wa = submit(conn, source="print(0)")
    _process_next(conn, problem)
    _process_next(conn, problem)
    assert status_of(conn, ac) == ("AC", 100, 2, 2, True)
    assert status_of(conn, wa) == ("PARTIAL", 50, 1, 2, True)  # test 2 expects 0
    # F10: sample test (1) stores output_preview, hidden test (2) stores NULL.
    previews = conn.execute(
        "SELECT testcase_id, output_preview FROM submission_results"
        " WHERE submission_id = %s ORDER BY testcase_id",
        (wa,),
    ).fetchall()
    assert previews == [(1, "0\n"), (2, None)]


# --- F2: test_runs queue, stale recovery ---


def test_claim_and_parallel_test_runs(conn, problem):
    ids = {queue_run(conn, custom_input=f"{i} 1\n") for i in range(20)}
    claimed: list[int] = []
    lock = threading.Lock()

    def claim_all():
        with psycopg.connect(TEST_DATABASE_URL, autocommit=True) as c:
            while (job := db.claim_test_run(c)) is not None:
                with lock:
                    claimed.append(job.id)

    threads = [threading.Thread(target=claim_all) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sorted(claimed) == sorted(ids)


def test_recover_stale_test_runs(conn, problem):
    old, recent = queue_run(conn), queue_run(conn)
    db.claim_test_run(conn)
    db.claim_test_run(conn)
    conn.execute(
        "UPDATE test_runs SET judging_started_at = now() - interval '10 minutes' WHERE id = %s",
        (old,),
    )
    assert db.recover_stale_test_runs(conn, 120) == 1
    assert run_state(conn, old)[0] == "PENDING"
    assert run_state(conn, recent)[0] == "JUDGING"


def test_save_test_run_raises_when_lost(conn, problem):
    rid = queue_run(conn)
    db.claim_test_run(conn)
    conn.execute("UPDATE test_runs SET status = 'PENDING' WHERE id = %s", (rid,))
    outcome = make_run_outcome(verdict="OK", stdout="8\n", stderr="", time_ms=4, memory_kb=1024)
    with pytest.raises(db.JobLostError):
        db.save_test_run(conn, rid, outcome)
    assert run_state(conn, rid)[0] == "PENDING"


def test_test_run_unsupported_language_is_se(conn, problem):
    rid = queue_run(conn)
    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problem))
    run_job = db.claim_test_run(conn)
    worker.process_test_run(conn, settings, {}, run_job)
    assert run_state(conn, rid) == ("SE", None, None, None, None, True)


@pytest.mark.skipif(not CAN_RUN_CODE, reason="needs Linux + python3")
def test_test_run_end_to_end(conn, problem):
    # Test runs must still work even when a problem has zero testcases.
    conn.execute("DELETE FROM testcases")
    ok_id = queue_run(conn, source="print(sum(map(int, input().split())))", custom_input="10 32\n")
    ce_id = queue_run(conn, source="def broken(\n", custom_input="")
    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problem))
    langs = load_languages()

    assert worker.step_once(conn, settings, langs) is True
    assert worker.step_once(conn, settings, langs) is True

    assert run_state(conn, ok_id) == ("DONE", "OK", "42\n", "", None, True)
    status, verdict, stdout, stderr, compile_out, finished = run_state(conn, ce_id)
    assert (status, verdict, stdout, stderr, finished) == ("CE", None, None, None, True)
    assert compile_out and "SyntaxError" in compile_out


# --- F11: plagiarism queue, stale recovery, best-submission selection, 3-tier priority ---


def test_step_once_priority_runs_then_submissions_then_plagiarism(conn, problem):
    """FEATURES §3: judge claims test_runs -> submissions -> plagiarism_jobs."""
    pid = queue_plagiarism(conn)
    sid = submit(conn)
    rid = queue_run(conn)
    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problem))

    assert worker.step_once(conn, settings, {}) is True
    assert run_state(conn, rid)[0] == "SE"
    assert status_of(conn, sid)[0] == "PENDING"
    assert plagiarism_state(conn, pid)[0] == "PENDING"

    assert worker.step_once(conn, settings, {}) is True
    assert status_of(conn, sid)[0] == "SE"
    assert plagiarism_state(conn, pid)[0] == "PENDING"

    assert worker.step_once(conn, settings, {}) is True
    assert plagiarism_state(conn, pid) == ("DONE", None, True)

    assert worker.step_once(conn, settings, {}) is False


def test_plagiarism_stale_recovery_and_job_lost(conn, problem):
    old, recent = queue_plagiarism(conn), queue_plagiarism(conn)
    db.claim_plagiarism_job(conn)
    db.claim_plagiarism_job(conn)
    conn.execute(
        "UPDATE plagiarism_jobs SET started_at = now() - interval '10 minutes' WHERE id = %s",
        (old,),
    )
    assert db.recover_stale_plagiarism_jobs(conn, 120) == 1
    assert plagiarism_state(conn, old)[0] == "PENDING"
    assert plagiarism_state(conn, recent)[0] == "RUNNING"

    # Lost job rolls back pair insert.
    conn.execute("UPDATE plagiarism_jobs SET status = 'PENDING' WHERE id = %s", (recent,))
    sub_a = submit(conn, status="AC", score=100)
    sub_b = submit(conn, status="AC", score=100)
    with pytest.raises(db.JobLostError):
        db.save_plagiarism_result(conn, recent, [PlagiarismPairResult(sub_a, sub_b, 0.95)])
    pair_count = conn.execute(
        "SELECT count(*) FROM plagiarism_pairs WHERE job_id = %s", (recent,)
    ).fetchone()[0]
    assert pair_count == 0


def test_plagiarism_job_end_to_end_uses_best_student_submission(conn, problem):
    """FEATURES §4 F11 / §5: copied solutions >= 0.8, unrelated omitted, admin excluded."""
    u2 = add_user(conn, "s2")
    u3 = add_user(conn, "s3")
    admin_id = add_user(conn, "teacher", role="admin")

    base_code = (
        "import sys\n"
        "def solve(nums):\n"
        "    total = 0\n"
        "    for x in nums:\n"
        "        if x > 0:\n"
        "            total += x * 2\n"
        "        else:\n"
        "            total -= x\n"
        "    return total\n"
        "print(solve(list(map(int, sys.stdin.read().split()))))\n"
    )
    copied_code = (
        "import sys\n"
        "# renamed identifiers\n"
        "def calc(arr):\n"
        "    ans = 0\n"
        "    for v in arr:\n"
        "        if v > 0:\n"
        "            ans += v * 2\n"
        "        else:\n"
        "            ans -= v\n"
        "    return ans\n"
        "print(calc(list(map(int, sys.stdin.read().split()))))\n"
    )
    unrelated_code = (
        "from collections import deque\n"
        "q = deque([1, 2, 3])\n"
        "seen = set()\n"
        "while q:\n"
        "    node = q.popleft()\n"
        "    seen.add(node)\n"
        "print(len(seen))\n"
    )

    # User 1 has a lower-scoring submission (unrelated) AND a higher-scoring submission (base_code).
    submit(conn, source=unrelated_code, user_id=1, status="WA", score=0)
    s1_best = submit(conn, source=base_code, user_id=1, status="AC", score=100)
    # User 2 has two tied 100-pt submissions; newest (copied_code) must be selected.
    submit(conn, source=unrelated_code, user_id=u2, status="AC", score=100)
    s2_best = submit(conn, source=copied_code, user_id=u2, status="AC", score=100)
    # User 3 wrote an unrelated solution.
    submit(conn, source=unrelated_code, user_id=u3, status="AC", score=100)
    # Admin's identical reference solution must NOT be flagged.
    submit(conn, source=base_code, user_id=admin_id, status="AC", score=100)

    job_id = queue_plagiarism(conn)
    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problem))
    assert worker.step_once(conn, settings, {}) is True
    assert plagiarism_state(conn, job_id) == ("DONE", None, True)

    rows = conn.execute(
        "SELECT submission_a, submission_b, similarity FROM plagiarism_pairs"
        " WHERE job_id = %s ORDER BY similarity DESC",
        (job_id,),
    ).fetchall()
    assert len(rows) == 1
    assert rows[0][0] == min(s1_best, s2_best)
    assert rows[0][1] == max(s1_best, s2_best)
    assert rows[0][2] >= 0.8


# --- F16: Multiple judge workers load test (3 workers, 30 submissions at once) ---


@pytest.mark.skipif(not CAN_RUN_CODE, reason="needs Linux + python3")
def test_three_workers_judge_thirty_submissions_once_each(conn, problem):
    """FEATURES §4 F16 / §5: 30 submissions with 3 workers -> all judged once, right verdicts."""
    variants = [
        ("print(sum(map(int, input().split())))", "AC", 100),
        ("print(0)", "PARTIAL", 50),  # test 2 expects 0
        ("print(999)", "WA", 0),
        ("def broken(\n", "CE", 0),
    ]
    expected: dict[int, tuple[str, int]] = {}
    for i in range(30):
        src, exp_status, exp_score = variants[i % len(variants)]
        sid = submit(conn, source=src)
        expected[sid] = (exp_status, exp_score)

    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problem))
    langs = load_languages()
    claimed_ids: list[int] = []
    lock = threading.Lock()

    def run_worker():
        with psycopg.connect(TEST_DATABASE_URL, autocommit=True) as c:
            while (job := db.claim_job(c)) is not None:
                with lock:
                    claimed_ids.append(job.id)
                worker.process_job(c, settings, langs, job)

    threads = [threading.Thread(target=run_worker) for _ in range(3)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # Every submission claimed and judged exactly once.
    assert len(claimed_ids) == 30
    assert sorted(claimed_ids) == sorted(expected)

    # Every submission reached the exact expected verdict and score.
    for sid, (exp_status, exp_score) in expected.items():
        status, score, _, _, judged = status_of(conn, sid)
        assert (status, score, judged) == (exp_status, exp_score, True)
