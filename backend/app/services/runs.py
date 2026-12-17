"""F2: run code once on custom input. No points, no comparison. The backend only INSERTs
PENDING rows; the judge does the rest (FEATURES §3 column ownership)."""

import logging
from datetime import timedelta

from sqlalchemy import delete, func
from sqlalchemy.orm import Session

from app.config import Settings
from app.deps import CurrentUser
from app.errors import AppError
from app.models import TestRun
from app.schemas.runs import RunDetail, RunRequest, RunResponse
from app.services.contests import ensure_accepting_submissions, utc_now
from app.services.limits import enforce_cooldown, validate_source
from app.services.problems import get_contest_problem

logger = logging.getLogger(__name__)

PENDING = "PENDING"
RUN_RETENTION = timedelta(hours=24)


def create_run(
    db: Session,
    contest_id: int,
    problem_id: int,
    user: CurrentUser,
    body: RunRequest,
    settings: Settings,
) -> RunResponse:
    contest, problem, _ = get_contest_problem(db, contest_id, problem_id, user)
    ensure_accepting_submissions(contest, user, utc_now())
    validate_source(body.language, body.source_code, settings.max_source_bytes)
    if len(body.input.encode()) > settings.run_max_input_bytes:
        raise AppError(
            413,
            "INPUT_TOO_LARGE",
            f"Input is too large (max {settings.run_max_input_bytes // 1024} KB)",
        )
    enforce_cooldown(
        db, user.id, TestRun.created_at, TestRun.user_id, settings.run_cooldown_seconds, "running"
    )
    run = TestRun(
        user_id=user.id,
        problem_id=problem.id,
        language=body.language,
        source_code=body.source_code,
        input=body.input,
        status=PENDING,
    )
    db.add(run)
    db.commit()
    return RunResponse(run_id=run.id, status=PENDING)


def get_run(db: Session, run_id: int, user: CurrentUser) -> RunDetail:
    run = db.get(TestRun, run_id)
    # 404 (not 403) for someone else's run, so its existence isn't revealed.
    if run is None or (run.user_id != user.id and not user.is_admin):
        raise AppError(404, "NOT_FOUND", "Run not found")
    return RunDetail.model_validate(run)


def delete_old_runs(db: Session) -> int:
    """Test runs are throwaway: drop those older than 24 h. Returns how many were deleted."""
    result = db.execute(delete(TestRun).where(TestRun.created_at < func.now() - RUN_RETENTION))
    db.commit()
    return result.rowcount
