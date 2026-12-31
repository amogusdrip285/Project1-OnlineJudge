"""Admin reads and contest-problem edits used by the admin pages: list/get problems, get a
contest with its settings, change or remove an attached problem, and all submissions."""

import logging

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.constants import PRACTICE_CONTEST_CODE
from app.errors import AppError
from app.models import Contest, ContestProblem, Problem, Submission, Testcase, User
from app.pagination import PageParams
from app.schemas import Page
from app.schemas.admin import (
    AdminContest,
    AdminContestProblem,
    AdminProblem,
    AdminProblemListItem,
    AdminSubmissionItem,
    ContestProblemOut,
    ContestProblemUpdate,
)
from app.services.problems import LIKE_ESCAPE, like_pattern

logger = logging.getLogger(__name__)


def _get_or_404[T](db: Session, model: type[T], entity_id: int, label: str) -> T:
    entity = db.get(model, entity_id)
    if entity is None:
        raise AppError(404, "NOT_FOUND", f"{label} not found")
    return entity


def get_contest(db: Session, contest_id: int) -> AdminContest:
    return AdminContest.model_validate(_get_or_404(db, Contest, contest_id, "Contest"))


def get_problem(db: Session, problem_id: int) -> AdminProblem:
    return AdminProblem.model_validate(_get_or_404(db, Problem, problem_id, "Problem"))


def _testcase_count():
    return (
        select(func.count())
        .where(Testcase.problem_id == Problem.id)
        .correlate(Problem)
        .scalar_subquery()
    )


def list_problems(
    db: Session, search: str | None, params: PageParams
) -> Page[AdminProblemListItem]:
    contest_count = (
        select(func.count())
        .select_from(ContestProblem)
        .join(Contest, Contest.id == ContestProblem.contest_id)
        .where(ContestProblem.problem_id == Problem.id, Contest.code != PRACTICE_CONTEST_CODE)
        .correlate(Problem)
        .scalar_subquery()
    )
    query = select(Problem, _testcase_count(), contest_count)
    term = (search or "").strip()
    if term:
        pattern = like_pattern(term)
        query = query.where(
            or_(
                Problem.title.ilike(pattern, escape=LIKE_ESCAPE),
                Problem.title_vi.ilike(pattern, escape=LIKE_ESCAPE),
                Problem.code.ilike(pattern, escape=LIKE_ESCAPE),
            )
        )
    count_query = select(func.count()).select_from(
        query.with_only_columns(Problem.id).order_by(None).subquery()
    )
    total = db.scalar(count_query) or 0
    rows = db.execute(
        query.order_by(Problem.id.desc()).offset(params.offset).limit(params.size)
    ).all()
    return Page(
        items=[
            AdminProblemListItem(
                id=problem.id,
                code=problem.code,
                title=problem.title,
                title_vi=problem.title_vi,
                level=problem.level,
                is_practice=problem.is_practice,
                tags=problem.tags,
                testcase_count=tests,
                contest_count=contests,
            )
            for problem, tests, contests in rows
        ],
        page=params.page,
        size=params.size,
        total=total,
    )


def list_contest_problems(db: Session, contest_id: int) -> list[AdminContestProblem]:
    _get_or_404(db, Contest, contest_id, "Contest")
    submission_count = (
        select(func.count())
        .where(Submission.contest_id == contest_id, Submission.problem_id == Problem.id)
        .correlate(Problem)
        .scalar_subquery()
    )
    rows = db.execute(
        select(Problem, ContestProblem, _testcase_count(), submission_count)
        .join(ContestProblem, ContestProblem.problem_id == Problem.id)
        .where(ContestProblem.contest_id == contest_id)
        .order_by(ContestProblem.order_index, Problem.id)
    ).all()
    return [
        AdminContestProblem(
            problem_id=problem.id,
            code=problem.code,
            title=problem.title,
            title_vi=problem.title_vi,
            level=problem.level,
            max_points=link.max_points,
            order_index=link.order_index,
            testcase_count=tests,
            submission_count=submissions,
        )
        for problem, link, tests, submissions in rows
    ]


def _get_link(db: Session, contest_id: int, problem_id: int) -> ContestProblem:
    link = db.get(ContestProblem, (contest_id, problem_id))
    if link is None:
        raise AppError(404, "NOT_FOUND", "Problem is not in this contest")
    return link


def update_contest_problem(
    db: Session, contest_id: int, problem_id: int, body: ContestProblemUpdate
) -> ContestProblemOut:
    """Past submissions keep the `max_points` they were judged with (a snapshot); rejudging
    does not change it either."""
    link = _get_link(db, contest_id, problem_id)
    for field, value in body.model_dump(exclude_unset=True).items():
        if value is None:
            raise AppError(400, "VALIDATION_ERROR", f"{field}: must not be null")
        setattr(link, field, value)
    db.commit()
    return ContestProblemOut.model_validate(link)


def detach_problem(db: Session, contest_id: int, problem_id: int) -> None:
    """Removes the problem from the contest. Its submissions are kept but no longer count."""
    db.delete(_get_link(db, contest_id, problem_id))
    db.commit()
    logger.info("Detached problem %s from contest %s", problem_id, contest_id)


def list_contest_submissions(
    db: Session,
    contest_id: int,
    params: PageParams,
    problem_id: int | None,
    status: str | None,
    search: str | None,
) -> Page[AdminSubmissionItem]:
    """Everyone's submissions in a contest, newest first."""
    _get_or_404(db, Contest, contest_id, "Contest")
    query = (
        select(Submission, Problem.title, Problem.title_vi, User)
        .join(Problem, Problem.id == Submission.problem_id)
        .join(User, User.id == Submission.user_id)
        .where(Submission.contest_id == contest_id)
    )
    if problem_id is not None:
        query = query.where(Submission.problem_id == problem_id)
    if status is not None:
        query = query.where(Submission.status == status)
    term = (search or "").strip()
    if term:
        pattern = like_pattern(term)
        query = query.where(
            or_(
                User.username.ilike(pattern, escape=LIKE_ESCAPE),
                User.full_name.ilike(pattern, escape=LIKE_ESCAPE),
            )
        )
    count_query = select(func.count()).select_from(
        query.with_only_columns(Submission.id).order_by(None).subquery()
    )
    total = db.scalar(count_query) or 0
    rows = db.execute(
        query.order_by(Submission.id.desc()).offset(params.offset).limit(params.size)
    ).all()
    return Page(
        items=[
            AdminSubmissionItem(
                id=sub.id,
                problem_id=sub.problem_id,
                problem_title=title,
                problem_title_vi=title_vi,
                language=sub.language,
                status=sub.status,
                score=sub.score,
                max_points=sub.max_points,
                tests_passed=sub.tests_passed,
                tests_total=sub.tests_total,
                time_ms=sub.time_ms,
                memory_kb=sub.memory_kb,
                created_at=sub.created_at,
                username=owner.username,
                full_name=owner.full_name,
            )
            for sub, title, title_vi, owner in rows
        ],
        page=params.page,
        size=params.size,
        total=total,
    )
