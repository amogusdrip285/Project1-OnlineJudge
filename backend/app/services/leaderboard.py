"""F1 leaderboard and F5 score export: one table of students x problems, computed on request.

Ranking: total_score DESC, then last_improvement_at ASC (earlier is better; users with 0 points
have none and come last), then username. Same total and same time -> same rank (1, 1, 3).
"""

from collections import defaultdict
from dataclasses import dataclass, replace
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.deps import ADMIN_ROLE, CurrentUser
from app.errors import AppError
from app.models import Contest, ContestParticipant, ContestProblem, Problem, User
from app.pagination import PageParams
from app.schemas.leaderboard import (
    LeaderboardCell,
    LeaderboardPage,
    LeaderboardProblem,
    LeaderboardRow,
    LeaderboardUser,
)
from app.services.contests import get_visible_contest
from app.services.scoring import BestScore, contest_best_scores


@dataclass(frozen=True)
class Standing:
    rank: int
    user: User
    total_score: int
    solved_count: int
    last_improvement_at: datetime | None
    cells: tuple[LeaderboardCell, ...]


def contest_problems(db: Session, contest_id: int) -> list[LeaderboardProblem]:
    rows = db.execute(
        select(Problem.id, Problem.code, ContestProblem.max_points)
        .join(ContestProblem, ContestProblem.problem_id == Problem.id)
        .where(ContestProblem.contest_id == contest_id)
        .order_by(ContestProblem.order_index, Problem.id)
    ).all()
    return [LeaderboardProblem(problem_id=pid, code=code, max_points=mp) for pid, code, mp in rows]


def student_participants(db: Session, contest: Contest) -> frozenset[int] | None:
    """Student participants of a private contest; None for a public one (no restriction)."""
    if contest.is_public:
        return None
    ids = db.scalars(
        select(ContestParticipant.user_id)
        .join(User, User.id == ContestParticipant.user_id)
        .where(ContestParticipant.contest_id == contest.id, User.role != ADMIN_ROLE)
    ).all()
    return frozenset(ids)


def _sort_key(standing: Standing) -> tuple:
    time = standing.last_improvement_at
    # Users without a time (0 points) sort after everyone with one.
    return (-standing.total_score, time is None, time or datetime.min, standing.user.username)


def _tie_key(standing: Standing) -> tuple:
    return (standing.total_score, standing.last_improvement_at)


def _build_standing(
    user: User, scores: dict[int, BestScore], problems: list[LeaderboardProblem]
) -> Standing:
    cells = tuple(
        LeaderboardCell(
            problem_id=p.problem_id,
            score=scores[p.problem_id].score if p.problem_id in scores else 0,
            attempts=scores[p.problem_id].attempts if p.problem_id in scores else 0,
        )
        for p in problems
    )
    max_points = {p.problem_id: p.max_points for p in problems}
    reached = [s.reached_at for s in scores.values() if s.reached_at is not None]
    return Standing(
        rank=0,
        user=user,
        total_score=sum(cell.score for cell in cells),
        solved_count=sum(
            1 for pid, s in scores.items() if pid in max_points and s.score >= max_points[pid]
        ),
        last_improvement_at=max(reached) if reached else None,
        cells=cells,
    )


def _assign_ranks(standings: list[Standing]) -> list[Standing]:
    ranked: list[Standing] = []
    for position, standing in enumerate(sorted(standings, key=_sort_key), start=1):
        same_as_previous = ranked and _tie_key(ranked[-1]) == _tie_key(standing)
        rank = ranked[-1].rank if same_as_previous else position
        ranked.append(replace(standing, rank=rank))
    return ranked


def compute_standings(
    db: Session,
    contest_id: int,
    problems: list[LeaderboardProblem],
    participants: frozenset[int] | None = None,
) -> list[Standing]:
    """Ranked standings of every student with a submission (public contest), or of exactly
    the students in `participants` (private contest: someone removed from the contest drops
    out, and the CSV export lists participants who never submitted)."""
    by_user: dict[int, dict[int, BestScore]] = defaultdict(dict)
    for best in contest_best_scores(db, contest_id):
        by_user[best.user_id][best.problem_id] = best
    user_ids = set(by_user) if participants is None else set(participants)
    if not user_ids:
        return []
    users = db.scalars(select(User).where(User.id.in_(user_ids))).all()
    standings = [_build_standing(user, by_user.get(user.id, {}), problems) for user in users]
    return _assign_ranks(standings)


def get_leaderboard(
    db: Session, contest_id: int, user: CurrentUser, params: PageParams
) -> LeaderboardPage:
    contest = get_visible_contest(db, contest_id, user)
    if not contest.show_leaderboard and not user.is_admin:
        raise AppError(403, "LEADERBOARD_HIDDEN", "The leaderboard of this contest is hidden")
    problems = contest_problems(db, contest_id)
    standings = compute_standings(db, contest_id, problems, student_participants(db, contest))
    page = standings[params.offset : params.offset + params.size]
    return LeaderboardPage(
        problems=problems,
        items=[
            LeaderboardRow(
                rank=s.rank,
                user=LeaderboardUser(
                    id=s.user.id, username=s.user.username, full_name=s.user.full_name
                ),
                total_score=s.total_score,
                solved_count=s.solved_count,
                last_improvement_at=s.last_improvement_at,
                cells=list(s.cells),
            )
            for s in page
        ],
        page=params.page,
        size=params.size,
        total=len(standings),
    )
