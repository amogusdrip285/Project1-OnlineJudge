"""F17 practice mode.

Practice submissions belong to a built-in contest with code `practice`, so problems, submit, run
and submissions all work through the normal contest endpoints. The contest is created the first
time a problem is marked as practice. It never shows up in contest lists.
"""

from sqlalchemy import func, or_, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.constants import PRACTICE_CONTEST_CODE
from app.deps import CurrentUser
from app.models import Contest, ContestProblem, Problem
from app.pagination import PageParams
from app.schemas.practice import PracticePage, PracticeProblem
from app.services.problems import LIKE_ESCAPE, like_pattern
from app.services.scoring import best_scores, problem_stats

PRACTICE_POINTS = 100


def practice_contest_id(db: Session) -> int | None:
    return db.scalar(select(Contest.id).where(Contest.code == PRACTICE_CONTEST_CODE))


def _ensure_practice_contest(db: Session) -> int:
    db.execute(
        insert(Contest)
        .values(code=PRACTICE_CONTEST_CODE, title="Practice", show_leaderboard=False)
        .on_conflict_do_nothing(index_elements=["code"])
    )
    return db.scalars(select(Contest.id).where(Contest.code == PRACTICE_CONTEST_CODE)).one()


def sync_practice_link(db: Session, problem: Problem) -> None:
    """Attach or detach the problem from the practice contest to match `is_practice`.

    Past practice submissions are kept. The caller commits."""
    if problem.is_practice:
        db.execute(
            insert(ContestProblem)
            .values(
                contest_id=_ensure_practice_contest(db),
                problem_id=problem.id,
                max_points=PRACTICE_POINTS,
                order_index=0,  # before the library, which load_library puts in roadmap order
            )
            .on_conflict_do_nothing()
        )
        return
    contest_id = practice_contest_id(db)
    link = db.get(ContestProblem, (contest_id, problem.id)) if contest_id is not None else None
    if link is not None:
        db.delete(link)


def list_practice_problems(
    db: Session,
    user: CurrentUser,
    params: PageParams,
    tag: str | None,
    level: str | None,
    search: str | None,
) -> PracticePage:
    contest_id = practice_contest_id(db)
    if contest_id is None:
        return PracticePage(items=[], page=params.page, size=params.size, total=0, tags=[])

    base = (
        select(Problem, ContestProblem.max_points)
        .join(ContestProblem, ContestProblem.problem_id == Problem.id)
        .where(ContestProblem.contest_id == contest_id)
    )
    tag_rows = select(func.unnest(Problem.tags).label("tag")).where(Problem.is_practice.is_(True))
    tags = db.scalars(select(tag_rows.subquery().c.tag).distinct()).all()

    if tag:
        base = base.where(Problem.tags.any(tag))
    if level:
        base = base.where(Problem.level == level)
    term = (search or "").strip()
    if term:
        pattern = like_pattern(term)
        base = base.where(
            or_(
                Problem.title.ilike(pattern, escape=LIKE_ESCAPE),
                Problem.title_vi.ilike(pattern, escape=LIKE_ESCAPE),
                Problem.code.ilike(pattern, escape=LIKE_ESCAPE),
            )
        )

    total = db.scalar(select(func.count()).select_from(base.subquery())) or 0
    rows = db.execute(
        base.order_by(ContestProblem.order_index, Problem.id)
        .offset(params.offset)
        .limit(params.size)
    ).all()
    scores = best_scores(db, user.id, contest_id)
    stats = problem_stats(db, contest_id, include_admins=True)
    items = [
        PracticeProblem(
            id=problem.id,
            contest_id=contest_id,
            code=problem.code,
            title=problem.title,
            title_vi=problem.title_vi,
            level=problem.level,
            tags=problem.tags,
            max_points=max_points,
            points_earned=scores.get(problem.id, 0),
            is_complete=scores.get(problem.id, 0) == max_points,
            solved_count=stats.get(problem.id, (0, 0))[0],
            attempted_count=stats.get(problem.id, (0, 0))[1],
        )
        for problem, max_points in rows
    ]
    return PracticePage(
        items=items, page=params.page, size=params.size, total=total, tags=sorted(tags)
    )
