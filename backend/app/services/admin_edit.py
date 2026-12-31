"""Admin edits: PATCH contest/problem (F1 show_leaderboard, F9 checker fields) and the custom
checker upload (F9)."""

import logging
from pathlib import Path

from sqlalchemy.orm import Session

from app.errors import AppError
from app.models import Contest, Problem
from app.schemas.admin import (
    AdminContest,
    AdminProblem,
    CheckerUploadResponse,
    ContestUpdate,
    ProblemUpdate,
)
from app.services.practice import sync_practice_link
from app.services.testcase_storage import checker_exists, write_checker

logger = logging.getLogger(__name__)

CUSTOM = "custom"
NULLABLE_CONTEST_FIELDS = ("start_time", "end_time")  # null = no limit on that side


def _get_or_404[T](db: Session, model: type[T], entity_id: int, label: str) -> T:
    entity = db.get(model, entity_id)
    if entity is None:
        raise AppError(404, "NOT_FOUND", f"{label} not found")
    return entity


def _changes(body: ContestUpdate | ProblemUpdate, nullable: tuple[str, ...] = ()) -> dict:
    """Fields the client sent. `null` is only allowed where the column is nullable."""
    changes = body.model_dump(exclude_unset=True)
    for field, value in changes.items():
        if value is None and field not in nullable:
            raise AppError(400, "VALIDATION_ERROR", f"{field}: must not be null")
    return changes


def update_contest(db: Session, contest_id: int, body: ContestUpdate) -> AdminContest:
    contest = _get_or_404(db, Contest, contest_id, "Contest")
    changes = _changes(body, NULLABLE_CONTEST_FIELDS)
    start = changes.get("start_time", contest.start_time)
    end = changes.get("end_time", contest.end_time)
    if start is not None and end is not None and end <= start:
        raise AppError(400, "VALIDATION_ERROR", "end_time must be after start_time")
    for field, value in changes.items():
        setattr(contest, field, value)
    db.commit()
    logger.info("Updated contest %s: %s", contest_id, sorted(changes))
    return AdminContest.model_validate(contest)


def update_problem(
    db: Session, problem_id: int, body: ProblemUpdate, problems_dir: str | Path
) -> AdminProblem:
    problem = _get_or_404(db, Problem, problem_id, "Problem")
    changes = _changes(body)
    if changes.get("checker_type") == CUSTOM and not checker_exists(problems_dir, problem_id):
        raise AppError(
            400, "VALIDATION_ERROR", "checker_type: upload checker.cpp before choosing custom"
        )
    for field, value in changes.items():
        setattr(problem, field, value)
    if "is_practice" in changes:
        sync_practice_link(db, problem)
    db.commit()
    logger.info("Updated problem %s: %s", problem_id, sorted(changes))
    return AdminProblem.model_validate(problem)


def upload_checker(
    db: Session, problem_id: int, source: bytes, problems_dir: str | Path
) -> CheckerUploadResponse:
    """Saves the file only; set `checker_type` to `custom` (PATCH) to use it."""
    _get_or_404(db, Problem, problem_id, "Problem")
    if not source.strip():
        raise AppError(400, "VALIDATION_ERROR", "file: the checker is empty")
    try:
        source.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise AppError(400, "VALIDATION_ERROR", "file: the checker must be UTF-8 text") from exc
    try:
        write_checker(problems_dir, problem_id, source)
    except OSError as exc:
        logger.exception("Could not store the checker of problem %s", problem_id)
        raise AppError(503, "STORAGE_ERROR", "Could not save the checker; try again") from exc
    logger.info("Uploaded checker for problem %s (%d bytes)", problem_id, len(source))
    return CheckerUploadResponse(size_bytes=len(source))
