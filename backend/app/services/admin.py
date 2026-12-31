"""Admin: create contests and problems, attach problems to contests, upload testcases."""

import logging
from pathlib import Path

from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.constants import PRACTICE_CONTEST_CODE
from app.errors import UNIQUE_VIOLATION, AppError
from app.models import Contest, ContestProblem, Problem, Testcase
from app.schemas.admin import (
    AdminContest,
    AdminProblem,
    ContestCreate,
    ContestProblemCreate,
    ContestProblemOut,
    ProblemCreate,
    TestcaseUploadResponse,
)
from app.services.practice import sync_practice_link
from app.services.testcase_storage import (
    InvalidTestcaseZip,
    UploadedTest,
    install_tests,
    parse_testcase_zip,
    testcase_paths,
)

logger = logging.getLogger(__name__)


def _conflict(message: str) -> AppError:
    return AppError(409, "CONFLICT", message)


def _commit_or_conflict(db: Session, message: str) -> None:
    """Commit; a unique violation from a concurrent request becomes the same 409.

    Other violations (e.g. a row deleted meanwhile) go to the global handler (400)."""
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        if getattr(exc.orig, "sqlstate", None) == UNIQUE_VIOLATION:
            raise _conflict(message) from exc
        raise


def _flush_or_conflict(db: Session, message: str) -> None:
    try:
        db.flush()
    except IntegrityError as exc:
        db.rollback()
        if getattr(exc.orig, "sqlstate", None) == UNIQUE_VIOLATION:
            raise _conflict(message) from exc
        raise


def create_contest(db: Session, body: ContestCreate) -> AdminContest:
    if body.code == PRACTICE_CONTEST_CODE:
        raise _conflict(f"Contest code {body.code!r} is reserved for practice mode")
    message = f"Contest code {body.code!r} already exists"
    if db.scalar(select(Contest.id).where(Contest.code == body.code)) is not None:
        raise _conflict(message)
    contest = Contest(**body.model_dump())
    db.add(contest)
    _commit_or_conflict(db, message)
    logger.info("Created contest %s (%s)", contest.id, contest.code)
    return AdminContest.model_validate(contest)


def create_problem(db: Session, body: ProblemCreate) -> AdminProblem:
    message = f"Problem code {body.code!r} already exists"
    if db.scalar(select(Problem.id).where(Problem.code == body.code)) is not None:
        raise _conflict(message)
    problem = Problem(**body.model_dump())
    db.add(problem)
    if problem.is_practice:
        _flush_or_conflict(db, message)
        sync_practice_link(db, problem)
    _commit_or_conflict(db, message)
    logger.info("Created problem %s (%s)", problem.id, problem.code)
    return AdminProblem.model_validate(problem)


def _get_or_404[T](db: Session, model: type[T], entity_id: int, label: str) -> T:
    entity = db.get(model, entity_id)
    if entity is None:
        raise AppError(404, "NOT_FOUND", f"{label} not found")
    return entity


def attach_problem(db: Session, contest_id: int, body: ContestProblemCreate) -> ContestProblemOut:
    _get_or_404(db, Contest, contest_id, "Contest")
    _get_or_404(db, Problem, body.problem_id, "Problem")
    message = "Problem is already in this contest"
    if db.get(ContestProblem, (contest_id, body.problem_id)) is not None:
        raise _conflict(message)
    link = ContestProblem(contest_id=contest_id, **body.model_dump())
    db.add(link)
    _commit_or_conflict(db, message)
    logger.info("Attached problem %s to contest %s", body.problem_id, contest_id)
    return ContestProblemOut.model_validate(link)


def _replace_testcase_rows(
    db: Session, problem_id: int, pairs: list[UploadedTest], sample_count: int
) -> None:
    db.execute(delete(Testcase).where(Testcase.problem_id == problem_id))
    for pair in pairs:
        input_path, output_path = testcase_paths(problem_id, pair.order_index)
        db.add(
            Testcase(
                problem_id=problem_id,
                order_index=pair.order_index,
                input_path=input_path,
                output_path=output_path,
                is_sample=pair.order_index <= sample_count,
            )
        )
    db.flush()


def upload_testcases(
    db: Session, problem_id: int, zip_data: bytes, sample_count: int, problems_dir: str | Path
) -> TestcaseUploadResponse:
    """Replace all testcases of a problem: files and rows change together or not at all."""
    _get_or_404(db, Problem, problem_id, "Problem")
    try:
        pairs = parse_testcase_zip(zip_data)
    except InvalidTestcaseZip as exc:
        raise AppError(400, "VALIDATION_ERROR", str(exc)) from exc
    if sample_count > len(pairs):
        raise AppError(
            400, "VALIDATION_ERROR", f"sample_count ({sample_count}) exceeds {len(pairs)} tests"
        )

    try:
        _replace_testcase_rows(db, problem_id, pairs, sample_count)
        install_tests(problems_dir, problem_id, pairs, commit=db.commit)
    except OSError as exc:
        db.rollback()
        logger.exception("Could not store testcases for problem %s", problem_id)
        raise AppError(
            503, "STORAGE_ERROR", "Could not save the testcase files; please try again"
        ) from exc
    except BaseException:
        db.rollback()
        raise
    logger.info("Uploaded %d testcases for problem %s", len(pairs), problem_id)
    return TestcaseUploadResponse(testcase_count=len(pairs))
