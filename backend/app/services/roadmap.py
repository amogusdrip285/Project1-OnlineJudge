"""F21 learning roadmap. The structure is stored as one document (`scripts/load_library.py`); the
problems in it are ordinary practice problems, solved in the hidden practice contest."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.deps import CurrentUser
from app.models import ContestProblem, Problem, Roadmap
from app.schemas.roadmap import (
    RoadmapContent,
    RoadmapGroup,
    RoadmapLevel,
    RoadmapOut,
    RoadmapProblem,
    RoadmapTopic,
)
from app.services.practice import practice_contest_id
from app.services.scoring import best_scores

ROADMAP_CODE = "main"


def _problems_by_code(
    db: Session, user: CurrentUser, contest_id: int, codes: set[str]
) -> dict[str, RoadmapProblem]:
    rows = db.execute(
        select(
            Problem.id,
            Problem.code,
            Problem.title,
            Problem.title_vi,
            Problem.level,
            ContestProblem.max_points,
        )
        .join(ContestProblem, ContestProblem.problem_id == Problem.id)
        .where(ContestProblem.contest_id == contest_id, Problem.code.in_(codes))
    ).all()
    scores = best_scores(db, user.id, contest_id)
    return {
        row.code: RoadmapProblem(
            **row._mapping,
            points_earned=scores.get(row.id, 0),
            is_complete=scores.get(row.id, 0) == row.max_points,
        )
        for row in rows
    }


def get_roadmap(db: Session, user: CurrentUser) -> RoadmapOut:
    """The roadmap with the user's progress. Problems that are not in practice (an admin switched
    it off) are left out, and so are topics, groups and levels that become empty."""
    contest_id = practice_contest_id(db)
    stored = db.get(Roadmap, ROADMAP_CODE)
    if contest_id is None or stored is None:
        return RoadmapOut(contest_id=contest_id, levels=[])
    content = RoadmapContent.model_validate(stored.content)
    codes = {code for topic in content.topics() for code in topic.problems}
    problems = _problems_by_code(db, user, contest_id, codes)

    levels = []
    for position, level in enumerate(content.levels):
        groups = []
        for group in level.groups:
            topics = [
                RoadmapTopic(
                    **topic.model_dump(exclude={"problems"}),
                    problems=[problems[code] for code in topic.problems if code in problems],
                )
                for topic in group.topics
            ]
            topics = [topic for topic in topics if topic.problems]
            if topics:
                groups.append(
                    RoadmapGroup(title=group.title, title_vi=group.title_vi, topics=topics)
                )
        if groups:
            levels.append(
                RoadmapLevel(
                    **level.model_dump(exclude={"groups"}), position=position, groups=groups
                )
            )
    return RoadmapOut(contest_id=contest_id, levels=levels)
