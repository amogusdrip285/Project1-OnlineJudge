"""Points earned = the user's best score per problem in a contest (MASTER_PLAN §6.2).

Contest-wide tables (leaderboard F1, CSV export F5, problem stats F8) leave out admins, so a
teacher testing their own solutions doesn't show up in the class results. Practice (F17) has no
class results, so its problem stats count every account.
"""

from dataclasses import dataclass
from datetime import datetime

from sqlalchemy import Subquery, and_, func, select
from sqlalchemy.orm import Session

from app.deps import ADMIN_ROLE
from app.models import ContestProblem, Submission, User


@dataclass(frozen=True)
class BestScore:
    user_id: int
    problem_id: int
    score: int  # MAX(score)
    attempts: int  # number of submissions
    reached_at: datetime | None  # first submission that reached `score`; None when score is 0


def best_scores(db: Session, user_id: int, contest_id: int) -> dict[int, int]:
    """{problem_id: MAX(score)} for one user in one contest, in a single GROUP BY query."""
    rows = db.execute(
        select(Submission.problem_id, func.max(Submission.score))
        .where(Submission.user_id == user_id, Submission.contest_id == contest_id)
        .group_by(Submission.problem_id)
    ).all()
    return {problem_id: score for problem_id, score in rows}


def _best_subquery(contest_id: int, *, include_admins: bool = False) -> Subquery:
    """(user_id, problem_id, best, attempts, max_points), attached problems only."""
    who = [] if include_admins else [User.role != ADMIN_ROLE]
    return (
        select(
            Submission.user_id,
            Submission.problem_id,
            func.max(Submission.score).label("best"),
            func.count().label("attempts"),
            ContestProblem.max_points,
        )
        .join(User, User.id == Submission.user_id)
        .join(
            ContestProblem,
            and_(
                ContestProblem.contest_id == Submission.contest_id,
                ContestProblem.problem_id == Submission.problem_id,
            ),
        )
        .where(Submission.contest_id == contest_id, *who)
        .group_by(Submission.user_id, Submission.problem_id, ContestProblem.max_points)
        .subquery("best")
    )


def contest_best_scores(db: Session, contest_id: int) -> list[BestScore]:
    """Every student's best score per problem of the contest, with attempts and the time the
    best score was first reached (for the leaderboard tie-break). Two queries in total."""
    best = _best_subquery(contest_id)
    reached = (
        select(
            Submission.user_id,
            Submission.problem_id,
            func.min(Submission.created_at).label("reached_at"),
        )
        .join(
            best,
            and_(
                best.c.user_id == Submission.user_id,
                best.c.problem_id == Submission.problem_id,
                best.c.best == Submission.score,
            ),
        )
        .where(Submission.contest_id == contest_id, best.c.best > 0)
        .group_by(Submission.user_id, Submission.problem_id)
        .subquery("reached")
    )
    rows = db.execute(
        select(
            best.c.user_id, best.c.problem_id, best.c.best, best.c.attempts, reached.c.reached_at
        ).outerjoin(
            reached,
            and_(reached.c.user_id == best.c.user_id, reached.c.problem_id == best.c.problem_id),
        )
    ).all()
    return [BestScore(*row) for row in rows]


def problem_stats(
    db: Session, contest_id: int, *, include_admins: bool = False
) -> dict[int, tuple[int, int]]:
    """{problem_id: (solved_count, attempted_count)} (FEATURES F8)."""
    best = _best_subquery(contest_id, include_admins=include_admins)
    rows = db.execute(
        select(
            best.c.problem_id,
            func.count().filter(best.c.best >= best.c.max_points),
            func.count(),
        ).group_by(best.c.problem_id)
    ).all()
    return {problem_id: (solved, attempted) for problem_id, solved, attempted in rows}
