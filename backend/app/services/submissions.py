"""Submit + read submissions. The backend only INSERTs PENDING rows (MASTER_PLAN §4.3)."""

from typing import Any

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.config import Settings
from app.deps import CurrentUser
from app.errors import AppError
from app.models import Contest, Problem, Submission, SubmissionResult, Testcase, User
from app.pagination import PageParams
from app.schemas import Page
from app.schemas.submissions import (
    MySubmissionItem,
    SampleResult,
    SubmissionDetail,
    SubmissionListItem,
    SubmitResponse,
    TestResultOut,
)
from app.services.contests import ensure_accepting_submissions, get_visible_contest, utc_now
from app.services.limits import enforce_cooldown, validate_source
from app.services.problems import LIKE_ESCAPE, get_contest_problem, like_pattern
from app.services.testcase_storage import read_sample_file

PENDING = "PENDING"


def _check_cooldown(db: Session, user_id: int, cooldown_seconds: int) -> None:
    enforce_cooldown(
        db, user_id, Submission.created_at, Submission.user_id, cooldown_seconds, "submitting"
    )


def submit(
    db: Session,
    contest_id: int,
    problem_id: int,
    user: CurrentUser,
    language: str,
    source_code: str,
    settings: Settings,
) -> SubmitResponse:
    contest, _, max_points = get_contest_problem(db, contest_id, problem_id, user)
    ensure_accepting_submissions(contest, user, utc_now())
    validate_source(language, source_code, settings.max_source_bytes)
    _check_cooldown(db, user.id, settings.submit_cooldown_seconds)

    submission = Submission(
        user_id=user.id,
        contest_id=contest_id,
        problem_id=problem_id,
        language=language,
        source_code=source_code,
        max_points=max_points,
        status=PENDING,
    )
    db.add(submission)
    db.commit()
    return SubmitResponse(submission_id=submission.id, status=PENDING)


def _list_fields(sub: Submission, title: str, title_vi: str) -> dict[str, Any]:
    return {
        "id": sub.id,
        "problem_id": sub.problem_id,
        "problem_title": title,
        "problem_title_vi": title_vi,
        "language": sub.language,
        "status": sub.status,
        "score": sub.score,
        "max_points": sub.max_points,
        "tests_passed": sub.tests_passed,
        "tests_total": sub.tests_total,
        "time_ms": sub.time_ms,
        "memory_kb": sub.memory_kb,
        "created_at": sub.created_at,
    }


def list_submissions(
    db: Session,
    contest_id: int,
    user: CurrentUser,
    params: PageParams,
    problem_id: int | None = None,
    user_id: int | None = None,
) -> Page[SubmissionListItem]:
    get_visible_contest(db, contest_id, user)
    # Students always see their own list; only admins may look at another user.
    owner_id = user_id if (user.is_admin and user_id is not None) else user.id

    filters = [Submission.contest_id == contest_id, Submission.user_id == owner_id]
    if problem_id is not None:
        filters.append(Submission.problem_id == problem_id)

    total = db.scalar(select(func.count()).select_from(Submission).where(*filters)) or 0
    rows = db.execute(
        select(Submission, Problem.title, Problem.title_vi)
        .join(Problem, Problem.id == Submission.problem_id)
        .where(*filters)
        .order_by(Submission.id.desc())
        .offset(params.offset)
        .limit(params.size)
    ).all()
    items = [SubmissionListItem(**_list_fields(*row)) for row in rows]
    return Page(items=items, page=params.page, size=params.size, total=total)


def list_my_submissions(
    db: Session,
    user: CurrentUser,
    params: PageParams,
    status: str | None,
    language: str | None,
    search: str | None,
) -> Page[MySubmissionItem]:
    """F22: the user's own submissions in every contest and in practice, newest first."""
    filters = [Submission.user_id == user.id]
    if status is not None:
        filters.append(Submission.status == status)
    if language is not None:
        filters.append(Submission.language == language)
    term = (search or "").strip()
    if term:
        pattern = like_pattern(term)
        filters.append(
            or_(
                Problem.title.ilike(pattern, escape=LIKE_ESCAPE),
                Problem.title_vi.ilike(pattern, escape=LIKE_ESCAPE),
                Problem.code.ilike(pattern, escape=LIKE_ESCAPE),
            )
        )
    query = (
        select(Submission, Problem.title, Problem.title_vi, Contest.code, Contest.title)
        .join(Problem, Problem.id == Submission.problem_id)
        .join(Contest, Contest.id == Submission.contest_id)
        .where(*filters)
    )
    count_query = select(func.count()).select_from(
        query.with_only_columns(Submission.id).subquery()
    )
    total = db.scalar(count_query) or 0
    rows = db.execute(
        query.order_by(Submission.id.desc()).offset(params.offset).limit(params.size)
    ).all()
    items = [
        MySubmissionItem(
            **_list_fields(sub, title, title_vi),
            contest_id=sub.contest_id,
            contest_code=contest_code,
            contest_title=contest_title,
        )
        for sub, title, title_vi, contest_code, contest_title in rows
    ]
    return Page(items=items, page=params.page, size=params.size, total=total)


def _sample_block(
    problems_dir: str, testcase: Testcase, result: SubmissionResult
) -> SampleResult | None:
    """F10: input/expected/output for sample tests only; hidden tests never show data."""
    if not testcase.is_sample:
        return None
    return SampleResult(
        input=read_sample_file(problems_dir, testcase.input_path),
        expected=read_sample_file(problems_dir, testcase.output_path),
        output=result.output_preview,
    )


def ensure_can_read(db: Session, submission_id: int, user: CurrentUser) -> None:
    """404 unless the submission exists and belongs to the user (admins may read any)."""
    owner_id = db.scalar(select(Submission.user_id).where(Submission.id == submission_id))
    if owner_id is None or (owner_id != user.id and not user.is_admin):
        raise AppError(404, "NOT_FOUND", "Submission not found")


def get_submission(
    db: Session, submission_id: int, user: CurrentUser, problems_dir: str
) -> SubmissionDetail:
    row = db.execute(
        select(Submission, Problem.title, Problem.title_vi, User)
        .join(Problem, Problem.id == Submission.problem_id)
        .join(User, User.id == Submission.user_id)
        .where(Submission.id == submission_id)
    ).first()
    # 404 (not 403) for someone else's submission, so its existence isn't revealed.
    if row is None or (row[0].user_id != user.id and not user.is_admin):
        raise AppError(404, "NOT_FOUND", "Submission not found")
    sub, title, title_vi, owner = row

    results = db.execute(
        select(Testcase, SubmissionResult)
        .join(Testcase, Testcase.id == SubmissionResult.testcase_id)
        .where(SubmissionResult.submission_id == sub.id)
        .order_by(Testcase.order_index)
    ).all()
    return SubmissionDetail(
        id=sub.id,
        contest_id=sub.contest_id,
        problem_id=sub.problem_id,
        problem_title=title,
        problem_title_vi=title_vi,
        language=sub.language,
        source_code=sub.source_code,
        status=sub.status,
        score=sub.score,
        max_points=sub.max_points,
        tests_passed=sub.tests_passed,
        tests_total=sub.tests_total,
        time_ms=sub.time_ms,
        memory_kb=sub.memory_kb,
        compile_output=sub.compile_output,
        username=owner.username,
        full_name=owner.full_name,
        created_at=sub.created_at,
        judged_at=sub.judged_at,
        results=[
            TestResultOut(
                order_index=testcase.order_index,
                verdict=result.verdict,
                time_ms=result.time_ms,
                memory_kb=result.memory_kb,
                is_sample=testcase.is_sample,
                sample=_sample_block(problems_dir, testcase, result),
            )
            for testcase, result in results
        ],
    )
