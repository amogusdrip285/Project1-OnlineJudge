"""Contests: visibility (public or participant, F6) and the time window (F3)."""

from datetime import UTC, datetime

from sqlalchemy import Select, exists, func, or_, select
from sqlalchemy.orm import Session

from app.constants import PRACTICE_CONTEST_CODE
from app.deps import CurrentUser
from app.errors import AppError
from app.models import Contest, ContestParticipant, ContestProblem
from app.pagination import PageParams
from app.schemas import Page
from app.schemas.contests import ContestDetail, ContestListItem, ContestStatus

UPCOMING: ContestStatus = "upcoming"
RUNNING: ContestStatus = "running"
ENDED: ContestStatus = "ended"


def utc_now() -> datetime:
    return datetime.now(UTC)


def contest_status(contest: Contest, now: datetime) -> ContestStatus:
    """`null` start/end time means no limit on that side (FEATURES F3)."""
    if contest.start_time is not None and now < contest.start_time:
        return UPCOMING
    if contest.end_time is not None and now > contest.end_time:
        return ENDED
    return RUNNING


def ensure_problems_open(contest: Contest, user: CurrentUser, now: datetime) -> None:
    """Students can't see the problems of a contest that hasn't started. Admins always can."""
    if not user.is_admin and contest_status(contest, now) == UPCOMING:
        raise AppError(403, "CONTEST_NOT_STARTED", "The contest has not started yet")


def ensure_accepting_submissions(contest: Contest, user: CurrentUser, now: datetime) -> None:
    """Students can only submit or run code while the contest is running."""
    ensure_problems_open(contest, user, now)
    if not user.is_admin and contest_status(contest, now) == ENDED:
        raise AppError(403, "CONTEST_ENDED", "The contest has ended")


def _visible(query: Select, user: CurrentUser) -> Select:
    """Admins see everything; students see public contests and private ones they are in."""
    if user.is_admin:
        return query
    is_participant = exists().where(
        ContestParticipant.contest_id == Contest.id, ContestParticipant.user_id == user.id
    )
    return query.where(or_(Contest.is_public.is_(True), is_participant))


def get_visible_contest(db: Session, contest_id: int, user: CurrentUser) -> Contest:
    """The contest, or 404 when it doesn't exist or the student can't see it."""
    contest = db.scalar(_visible(select(Contest).where(Contest.id == contest_id), user))
    if contest is None:
        raise AppError(404, "NOT_FOUND", "Contest not found")
    return contest


def list_contests(db: Session, user: CurrentUser, params: PageParams) -> Page[ContestListItem]:
    listed = Contest.code != PRACTICE_CONTEST_CODE  # F17: has its own page
    problem_count = (
        select(func.count())
        .where(ContestProblem.contest_id == Contest.id)
        .correlate(Contest)
        .scalar_subquery()
    )
    count_query = select(func.count()).select_from(Contest).where(listed)
    total = db.scalar(_visible(count_query, user)) or 0
    rows = db.execute(
        _visible(select(Contest, problem_count.label("problem_count")).where(listed), user)
        .order_by(Contest.start_time.desc().nulls_last(), Contest.id.desc())
        .offset(params.offset)
        .limit(params.size)
    ).all()
    now = utc_now()
    items = [
        ContestListItem(
            id=contest.id,
            code=contest.code,
            title=contest.title,
            start_time=contest.start_time,
            end_time=contest.end_time,
            problem_count=count,
            status=contest_status(contest, now),
            server_time=now,
        )
        for contest, count in rows
    ]
    return Page(items=items, page=params.page, size=params.size, total=total)


def get_contest(db: Session, contest_id: int, user: CurrentUser) -> ContestDetail:
    contest = get_visible_contest(db, contest_id, user)
    now = utc_now()
    return ContestDetail(
        id=contest.id,
        code=contest.code,
        title=contest.title,
        description=contest.description,
        start_time=contest.start_time,
        end_time=contest.end_time,
        status=contest_status(contest, now),
        server_time=now,
        show_leaderboard=contest.show_leaderboard,
    )
