"""DB tests for the judge (claim, stale recovery, result transaction, F2 test_runs, priority).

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
from judge.verdict import TestOutcome, aggregate_submission, make_run_outcome  # noqa: E402

CAN_RUN_CODE = shutil.which("python3") is not None and os.name == "posix"


@pytest.fixture
def conn():
    connection = psycopg.connect(TEST_DATABASE_URL, autocommit=True)
    connection.execute(
        "TRUNCATE submission_results, submissions, test_runs, testcases, contest_problems,"
        " problems, contests, users RESTART IDENTITY CASCADE"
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


def submit(conn, source="print(sum(map(int, input().split())))", language="python3") -> int:
    row = conn.execute(
        "INSERT INTO submissions (user_id, contest_id, problem_id, language, source_code,"
        " max_points) VALUES (1, 1, 1, %s, %s, 100) RETURNING id",
        (language, source),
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


def test_save_verdict_writes_everything_in_one_go(conn, problem):
    sid = submit(conn)
    db.claim_job(conn)
    outcomes = [TestOutcome(1, "AC", 5, 3000), TestOutcome(2, "WA", 7, 3100)]
    verdict = aggregate_submission(max_points=100, outcomes=outcomes)
    db.save_verdict(conn, sid, verdict, outcomes)
    assert status_of(conn, sid) == ("PARTIAL", 50, 1, 2, True)
    rows = conn.execute(
        "SELECT testcase_id, verdict, time_ms, memory_kb FROM submission_results"
        " WHERE submission_id = %s ORDER BY testcase_id",
        (sid,),
    ).fetchall()
    assert rows == [(1, "AC", 5, 3000), (2, "WA", 7, 3100)]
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


def test_load_problem_orders_testcases(conn, problem):
    info = db.load_problem(conn, 1)
    assert (info.time_limit_ms, info.memory_limit_mb) == (1000, 256)
    assert [c.input_path for c in info.cases] == ["1/tests/1.in", "1/tests/2.in"]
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
def test_pending_row_is_judged_end_to_end(conn, problem):
    ac = submit(conn)
    wa = submit(conn, source="print(0)")
    _process_next(conn, problem)
    _process_next(conn, problem)
    assert status_of(conn, ac) == ("AC", 100, 2, 2, True)
    assert status_of(conn, wa) == ("PARTIAL", 50, 1, 2, True)  # test 2 expects 0


# --- F2: test_runs queue, stale recovery, priority order ---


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


def test_step_once_prioritizes_test_runs_before_submissions(conn, problem):
    """FEATURES §3: judge claims test_runs before submissions."""
    sid = submit(conn)
    rid = queue_run(conn)
    settings = JudgeSettings(database_url=TEST_DATABASE_URL, problems_dir=str(problem))

    # First step must pick the test_run (even though the submission was inserted earlier).
    assert worker.step_once(conn, settings, {}) is True
    assert run_state(conn, rid)[0] == "SE"
    assert status_of(conn, sid)[0] == "PENDING"

    # Second step picks the submission.
    assert worker.step_once(conn, settings, {}) is True
    assert status_of(conn, sid)[0] == "SE"

    # Third step sees empty queues.
    assert worker.step_once(conn, settings, {}) is False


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
