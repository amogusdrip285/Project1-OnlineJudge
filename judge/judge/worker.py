"""Main judge loop: claim PENDING submission -> judge -> write result (MASTER_PLAN §7)."""

import logging
import signal
import time
from pathlib import Path

import psycopg

from judge import db
from judge.config import JudgeSettings, load_settings
from judge.engine import CaseFiles, judge_source
from judge.languages import LanguageConfig, load_languages
from judge.verdict import SubmissionVerdict, aggregate_submission

log = logging.getLogger("judge.worker")
STALE_CHECK_EVERY_SECONDS = 60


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
    """Judge one claimed job. Any unexpected error becomes verdict SE (§7.2 rule 2).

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
            )
            for c in problem.cases
        ]
        verdict, outcomes = judge_source(
            settings=settings,
            language=language,
            source_code=job.source_code,
            cases=cases,
            time_limit_ms=problem.time_limit_ms,
            memory_limit_mb=problem.memory_limit_mb,
            max_points=job.max_points,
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
                n = db.recover_stale(conn, settings.stale_after_seconds)
                if n:
                    log.warning("reset %d stale JUDGING submission(s) to PENDING", n)
                last_recover = time.monotonic()
            job = db.claim_job(conn)
            if job is None:
                time.sleep(settings.poll_interval_ms / 1000)
                continue
            process_job(conn, settings, languages, job)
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
