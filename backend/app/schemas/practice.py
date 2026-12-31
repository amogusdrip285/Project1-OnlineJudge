"""F17 practice mode ("Learning")."""

from app.schemas import ApiModel, Page
from app.schemas.problems import Level


class PracticeProblem(ApiModel):
    id: int
    contest_id: int  # the hidden practice contest: use it with the contest problem endpoints
    code: str
    title: str
    title_vi: str
    level: Level
    tags: list[str]
    max_points: int
    points_earned: int
    is_complete: bool
    solved_count: int
    attempted_count: int


class PracticePage(Page[PracticeProblem]):
    tags: list[str]  # every tag in use, for the filter
