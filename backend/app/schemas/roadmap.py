"""F21 learning roadmap: levels > groups > topics > problems."""

from app.schemas import ApiModel
from app.schemas.problems import Level


class RoadmapHeading(ApiModel):
    title: str
    title_vi: str


# --- What is stored: the shape of data/library/roadmap.yaml ---


class TopicContent(RoadmapHeading):
    slug: str
    description: str
    description_vi: str
    problems: list[str]  # problem codes


class GroupContent(RoadmapHeading):
    topics: list[TopicContent]


class LevelContent(RoadmapHeading):
    description: str
    description_vi: str
    groups: list[GroupContent]


class RoadmapContent(ApiModel):
    levels: list[LevelContent]

    def topics(self) -> list[TopicContent]:
        return [topic for level in self.levels for group in level.groups for topic in group.topics]


# --- What the API returns: problems with the progress of the current user ---


class RoadmapProblem(ApiModel):
    id: int
    code: str
    title: str
    title_vi: str
    level: Level
    max_points: int
    points_earned: int
    is_complete: bool


class RoadmapTopic(RoadmapHeading):
    slug: str
    description: str
    description_vi: str
    problems: list[RoadmapProblem]


class RoadmapGroup(RoadmapHeading):
    topics: list[RoadmapTopic]


class RoadmapLevel(RoadmapHeading):
    position: int  # 0-based, as in the source: it does not change when a level is hidden
    description: str
    description_vi: str
    groups: list[RoadmapGroup]


class RoadmapOut(ApiModel):
    contest_id: int | None  # the hidden practice contest; null while there is no practice problem
    levels: list[RoadmapLevel]
