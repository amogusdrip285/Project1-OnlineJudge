from typing import Literal

from app.schemas import ApiModel, Page

Level = Literal["easy", "medium", "hard"]
CheckerType = Literal["exact", "float", "custom"]


class ProblemListItem(ApiModel):
    id: int
    position: int  # 1-based place in the contest, independent of search and paging
    code: str
    title: str
    title_vi: str  # F21: empty if not translated
    level: Level
    max_points: int
    points_earned: int
    is_complete: bool
    solved_count: int  # F8: students with full score
    attempted_count: int  # F8: students with at least one submission


class ProblemPage(Page[ProblemListItem]):
    total_points_earned: int
    total_max_points: int


class SampleTest(ApiModel):
    input: str
    output: str


class ProblemDetail(ApiModel):
    id: int
    position: int  # 1-based place in the contest, independent of search and paging
    code: str
    title: str
    title_vi: str  # F21: empty if not translated
    statement_md: str
    statement_vi_md: str
    level: Level
    time_limit_ms: int
    memory_limit_mb: int
    max_points: int
    points_earned: int
    samples: list[SampleTest]
    languages: list[str]
    checker_type: CheckerType  # F9
    float_epsilon: float  # F9
