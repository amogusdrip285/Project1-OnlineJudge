"""Main judge loop: claim PENDING test_runs -> submissions -> plagiarism_jobs (FEATURES §3)."""

import logging
import signal
import time
from pathlib import Path

import psycopg

from judge import db
from judge.config import JudgeSettings, load_settings
from judge.engine import CaseFiles, judge_source, run_custom_input
from judge.languages import LanguageConfig, load_languages
from judge.plagiarism import PlagiarismPairResult, find_plagiarism_pairs
from judge.verdict import SubmissionVerdict, TestRunOutcome, aggregate_submission, make_run_outcome

log = logging.getLogger("judge.worker")
STALE_CHECK_EVERY_SECONDS = 60
CHECKER_FILENAME = "checker.cpp"


def _resolve_inside(root: Path, relative: str) -> Path:
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"testcase path escapes PROBLEMS_DIR: {relative}")
    if not path.is_file():
        raise FileNotFoundError(f"testcase file missing: {relative}")
    return path


def process_job(
    conn: psycopg.Connection,
    settings: JudgeSettings,
    languages: dict[str, LanguageConfig],
    job: db.Job,
) -> SubmissionVerdict | None:
    """Judge one claimed submission. Any unexpected error becomes verdict SE (§7.2 rule 2).

    Returns the saved verdict, or None if the job was taken away (stale recovery).
    """
    start = time.monotonic()
    try:
        language = languages.get(job.language)
        if language is None:
            raise LookupError(f"unsupported language {job.language!r}")
        problem = db.load_problem(conn, job.problem_id)
        root = Path(settings.problems_dir)
        # Resolve every file BEFORE compiling: a missing testcase is SE, not a partial score.
        cases = [
            CaseFiles(
                c.testcase_id,
                _resolve_inside(root, c.input_path),
                _resolve_inside(root, c.output_path),
                is_sample=c.is_sample,
            )
            for c in problem.cases
        ]
        checker_path = (
            _resolve_inside(root, f"{job.problem_id}/{CHECKER_FILENAME}")
            if problem.checker_type == "custom"
            else None
        )
        verdict, outcomes = judge_source(
            settings=settings,
            language=language,
            source_code=job.source_code,
            cases=cases,
            time_limit_ms=problem.time_limit_ms,
            memory_limit_mb=problem.memory_limit_mb,
            max_points=job.max_points,
            checker_type=problem.checker_type,
            float_epsilon=problem.float_epsilon,
            problem_id=job.problem_id,
            checker_path=checker_path,
        )
    except psycopg.OperationalError:
        raise  # DB problem: leave the job JUDGING; stale recovery will retry it
    except Exception:
        log.exception("submission %s: judge error", job.id)
        verdict = aggregate_submission(max_points=job.max_points, outcomes=[], system_error=True)
        outcomes = []

    try:
        db.save_verdict(conn, job.id, verdict, outcomes)
    except db.JobLostError:
        log.warning("submission %s: no longer JUDGING, result discarded", job.id)
        return None
    total_ms = int((time.monotonic() - start) * 1000)
    log.info(
        "submission id=%s lang=%s status=%s score=%s/%s tests=%s/%s total_ms=%s",
        job.id,
        job.language,
        verdict.status,
        verdict.score,
        job.max_points,
        verdict.tests_passed,
        verdict.tests_total,
        total_ms,
    )
    return verdict


def process_test_run(
    conn: psycopg.Connection,
    settings: JudgeSettings,
    languages: dict[str, LanguageConfig],
    run_job: db.TestRunJob,
) -> TestRunOutcome | None:
    """Execute one claimed F2 custom-input run. Any unexpected error becomes status SE.

    Returns the saved outcome, or None if the run was taken away (stale recovery).
    """
    start = time.monotonic()
    try:
        language = languages.get(run_job.language)
        if language is None:
            raise LookupError(f"unsupported language {run_job.language!r}")
        time_limit_ms, memory_limit_mb = db.load_problem_limits(conn, run_job.problem_id)
        outcome = run_custom_input(
            settings=settings,
            language=language,
            source_code=run_job.source_code,
            input_text=run_job.input,
            time_limit_ms=time_limit_ms,
            memory_limit_mb=memory_limit_mb,
        )
    except psycopg.OperationalError:
        raise  # DB problem: leave the run JUDGING; stale recovery will retry it
    except Exception:
        log.exception("test_run %s: judge error", run_job.id)
        outcome = make_run_outcome(system_error=True)

    try:
        db.save_test_run(conn, run_job.id, outcome)
    except db.JobLostError:
        log.warning("test_run %s: no longer JUDGING, result discarded", run_job.id)
        return None
    total_ms = int((time.monotonic() - start) * 1000)
    log.info(
        "test_run id=%s lang=%s status=%s verdict=%s total_ms=%s",
        run_job.id,
        run_job.language,
        outcome.status,
        outcome.verdict,
        total_ms,
    )
    return outcome


def process_plagiarism_job(
    conn: psycopg.Connection,
    settings: JudgeSettings,
    job: db.PlagiarismJobRow,
) -> list[PlagiarismPairResult] | None:
    """Run F11 plagiarism check for one problem in a contest. Errors mark the job FAILED."""
    start = time.monotonic()
    try:
        snippets = db.load_best_submissions(conn, job.contest_id, job.problem_id)
        pairs = find_plagiarism_pairs(snippets, min_similarity=settings.plagiarism_min_similarity)
    except psycopg.OperationalError:
        raise
    except Exception as exc:
        log.exception("plagiarism_job %s: failed", job.id)
        try:
            db.save_plagiarism_error(conn, job.id, str(exc)[:1000] or type(exc).__name__)
        except db.JobLostError:
            log.warning("plagiarism_job %s: no longer RUNNING, error discarded", job.id)
        return None

    try:
        db.save_plagiarism_result(conn, job.id, pairs)
    except db.JobLostError:
        log.warning("plagiarism_job %s: no longer RUNNING, result discarded", job.id)
        return None
    total_ms = int((time.monotonic() - start) * 1000)
    log.info(
        "plagiarism_job id=%s contest=%s problem=%s pairs=%s total_ms=%s",
        job.id,
        job.contest_id,
        job.problem_id,
        len(pairs),
        total_ms,
    )
    return pairs


def step_once(
    conn: psycopg.Connection,
    settings: JudgeSettings,
    languages: dict[str, LanguageConfig],
) -> bool:
    """Claim and run at most one job in priority order: test_runs -> submissions -> plagiarism.

    Returns True when a job was processed, False when all queues were empty.
    """
    run_job = db.claim_test_run(conn)
    if run_job is not None:
        process_test_run(conn, settings, languages, run_job)
        return True
    job = db.claim_job(conn)
    if job is not None:
        process_job(conn, settings, languages, job)
        return True
    plag_job = db.claim_plagiarism_job(conn)
    if plag_job is not None:
        process_plagiarism_job(conn, settings, plag_job)
        return True
    return False


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    settings = load_settings()
    languages = load_languages()

    stopping = False

    def _stop(*_: object) -> None:
        nonlocal stopping
        stopping = True

    signal.signal(signal.SIGTERM, _stop)
    signal.signal(signal.SIGINT, _stop)

    conn = None
    last_recover = 0.0
    log.info("judge started: waiting for jobs")
    while not stopping:
        try:
            if conn is None or conn.closed:
                conn = db.connect_when_ready(settings.database_url, stop=lambda: stopping)
                if conn is None:
                    break
                last_recover = 0.0  # recover right after (re)connecting
            if time.monotonic() - last_recover >= STALE_CHECK_EVERY_SECONDS:
                n_runs = db.recover_stale_test_runs(conn, settings.stale_after_seconds)
                if n_runs:
                    log.warning("reset %d stale JUDGING test_run(s) to PENDING", n_runs)
                n_subs = db.recover_stale(conn, settings.stale_after_seconds)
                if n_subs:
                    log.warning("reset %d stale JUDGING submission(s) to PENDING", n_subs)
                n_plag = db.recover_stale_plagiarism_jobs(conn, settings.stale_after_seconds)
                if n_plag:
                    log.warning("reset %d stale RUNNING plagiarism_job(s) to PENDING", n_plag)
                last_recover = time.monotonic()
            if not step_once(conn, settings, languages):
                time.sleep(settings.poll_interval_ms / 1000)
        except psycopg.OperationalError:
            log.exception("database connection lost, reconnecting")
            if conn is not None:
                conn.close()
            conn = None
            time.sleep(2)
        except Exception:
            # Never let one bad job kill the worker; the job stays JUDGING and stale
            # recovery hands it out again later.
            log.exception("unexpected error in judge loop, continuing")
            time.sleep(1)
    log.info("judge stopped")
