"""F22: who tried a problem and how it went, for everyone who can see the problem.

The practice contest always shows this and counts every account. In a real contest it follows
the leaderboard: hidden when the leaderboard is, and admins testing their own solutions are left
out. Source code is never part of it.
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.constants import FINAL_STATUSES, PRACTICE_CONTEST_CODE
from app.deps import ADMIN_ROLE, CurrentUser
from app.errors import AppError
from app.models import Submission, User
from app.pagination import PageParams
from app.schemas import Page
from app.schemas.submissions import FastestSolution, ProblemStats, ProblemSubmissionItem
from app.services.contests import ensure_problems_open, utc_now
from app.services.problems import get_contest_problem

AC = "AC"
FASTEST_COUNT = 5


def _filters(db: Session, contest_id: int, problem_id: int, user: CurrentUser) -> list:
    contest, _, _ = get_contest_problem(db, contest_id, problem_id, user)
    ensure_problems_open(contest, user, utc_now())
    filters = [Submission.contest_id == contest_id, Submission.problem_id == problem_id]
    if contest.code == PRACTICE_CONTEST_CODE:
        return filters
    if not contest.show_leaderboard and not user.is_admin:
        raise AppError(403, "LEADERBOARD_HIDDEN", "The results of this contest are hidden")
    return [*filters, User.role != ADMIN_ROLE]


def get_problem_stats(
    db: Session, contest_id: int, problem_id: int, user: CurrentUser
) -> ProblemStats:
    filters = _filters(db, contest_id, problem_id, user)
    people = func.count(func.distinct(Submission.user_id))
    total, attempted, solved = db.execute(
        select(func.count(), people, people.filter(Submission.status == AC))
        .select_from(Submission)
        .join(User, User.id == Submission.user_id)
        .where(*filters)
    ).one()
    verdicts = db.execute(
        select(Submission.status, func.count())
        .join(User, User.id == Submission.user_id)
        .where(*filters, Submission.status.in_(FINAL_STATUSES))
        .group_by(Submission.status)
    ).all()
    # Each person's fastest accepted solution, then the fastest people.
    best = (
        select(Submission.id)
        .join(User, User.id == Submission.user_id)
        .where(*filters, Submission.status == AC, Submission.time_ms.is_not(None))
        .distinct(Submission.user_id)
        .order_by(Submission.user_id, Submission.time_ms, Submission.id)
        .subquery()
    )
    fastest = db.execute(
        select(Submission, User)
        .join(User, User.id == Submission.user_id)
        .where(Submission.id.in_(select(best.c.id)))
        .order_by(Submission.time_ms, Submission.id)
        .limit(FASTEST_COUNT)
    ).all()
    return ProblemStats(
        submission_count=total,
        solved_count=solved,
        attempted_count=attempted,
        by_verdict={status: count for status, count in verdicts},
        fastest=[
            FastestSolution(
                username=owner.username,
                full_name=owner.full_name,
                language=sub.language,
                time_ms=sub.time_ms,
                memory_kb=sub.memory_kb,
            )
            for sub, owner in fastest
        ],
    )


def list_problem_submissions(
    db: Session,
    contest_id: int,
    problem_id: int,
    user: CurrentUser,
    params: PageParams,
    status: str | None,
) -> Page[ProblemSubmissionItem]:
    """Everyone's submissions to the problem, newest first."""
    filters = _filters(db, contest_id, problem_id, user)
    if status is not None:
        filters.append(Submission.status == status)
    query = select(Submission, User).join(User, User.id == Submission.user_id).where(*filters)
    total = (
        db.scalar(
            select(func.count()).select_from(query.with_only_columns(Submission.id).subquery())
        )
        or 0
    )
    rows = db.execute(
        query.order_by(Submission.id.desc()).offset(params.offset).limit(params.size)
    ).all()
    items = [
        ProblemSubmissionItem(
            id=sub.id,
            username=owner.username,
            full_name=owner.full_name,
            language=sub.language,
            status=sub.status,
            score=sub.score,
            max_points=sub.max_points,
            tests_passed=sub.tests_passed,
            tests_total=sub.tests_total,
            time_ms=sub.time_ms,
            memory_kb=sub.memory_kb,
            created_at=sub.created_at,
            can_open=user.is_admin or sub.user_id == user.id,
        )
        for sub, owner in rows
    ]
    return Page(items=items, page=params.page, size=params.size, total=total)
