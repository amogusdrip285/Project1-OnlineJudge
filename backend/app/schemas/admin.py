"""Admin request/response models (MASTER_PLAN §6.2 "Admin endpoints")."""

from datetime import UTC, datetime
from typing import Annotated, Literal

from pydantic import AfterValidator, Field, model_validator

from app.params import MAX_ID
from app.schemas import ApiModel, UtcDatetime
from app.schemas.problems import CheckerType, Level
from app.schemas.submissions import SubmissionListItem

CODE_PATTERN = r"^[A-Za-z0-9_-]+$"
MAX_CODE_LENGTH = 50
MAX_TITLE_LENGTH = 200
MAX_DESCRIPTION_LENGTH = 20_000
MAX_STATEMENT_LENGTH = 200_000
MIN_TIME_LIMIT_MS, MAX_TIME_LIMIT_MS = 100, 10_000
MIN_MEMORY_LIMIT_MB, MAX_MEMORY_LIMIT_MB = 16, 1024
MAX_POINTS_LIMIT = 10_000
MAX_ORDER_INDEX = 100_000
MAX_TAGS, MAX_TAG_LENGTH = 10, 30
MIN_FLOAT_EPSILON, MAX_FLOAT_EPSILON = 1e-12, 1.0


def clean_text(value: str) -> str:
    if "\x00" in value:
        raise ValueError("must not contain NUL bytes")
    return value


def _clean_optional(value: str | None) -> str | None:
    return None if value is None else clean_text(value)


def _not_blank(value: str) -> str:
    if not value.strip():
        raise ValueError("must not be blank")
    return value


def _assume_utc(value: datetime | None) -> datetime | None:
    """Naive timestamps are taken as UTC (MASTER_PLAN §4.1 stores everything in UTC)."""
    if value is not None and value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value


Code = Annotated[str, Field(min_length=1, max_length=MAX_CODE_LENGTH, pattern=CODE_PATTERN)]
Title = Annotated[
    str, Field(max_length=MAX_TITLE_LENGTH), AfterValidator(clean_text), AfterValidator(_not_blank)
]
TitleVi = Annotated[str, Field(max_length=MAX_TITLE_LENGTH), AfterValidator(clean_text)]
StatementVi = Annotated[str, Field(max_length=MAX_STATEMENT_LENGTH), AfterValidator(clean_text)]
Timestamp = Annotated[datetime | None, AfterValidator(_assume_utc)]


def _clean_tags(tags: list[str] | None) -> list[str] | None:
    """Trimmed, lower case, no duplicates, in the order given."""
    if tags is None:
        return None
    cleaned = dict.fromkeys(tag.strip().lower() for tag in tags)
    if any(not tag or "\x00" in tag for tag in cleaned):
        raise ValueError("tags must not be blank")
    return list(cleaned)


Tag = Annotated[str, Field(max_length=MAX_TAG_LENGTH)]


class ContestCreate(ApiModel):
    code: Code
    title: Title
    description: Annotated[
        str, Field(max_length=MAX_DESCRIPTION_LENGTH), AfterValidator(clean_text)
    ] = ""
    start_time: Timestamp = None
    end_time: Timestamp = None
    is_public: bool = True
    show_leaderboard: bool = True  # F1

    @model_validator(mode="after")
    def _end_after_start(self) -> "ContestCreate":
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time")
        return self


class AdminContest(ApiModel):
    id: int
    code: str
    title: str
    description: str
    start_time: UtcDatetime | None
    end_time: UtcDatetime | None
    is_public: bool
    show_leaderboard: bool


class ContestUpdate(ApiModel):
    """PATCH: only the fields sent are changed. `code` can't change (it names the CSV export)."""

    title: Title | None = None
    description: Annotated[
        str | None, Field(max_length=MAX_DESCRIPTION_LENGTH), AfterValidator(_clean_optional)
    ] = None
    start_time: Timestamp = None
    end_time: Timestamp = None
    is_public: bool | None = None
    show_leaderboard: bool | None = None


class ProblemCreate(ApiModel):
    code: Code
    title: Title
    statement_md: Annotated[str, Field(max_length=MAX_STATEMENT_LENGTH), AfterValidator(clean_text)]
    level: Level
    time_limit_ms: int = Field(default=1000, ge=MIN_TIME_LIMIT_MS, le=MAX_TIME_LIMIT_MS)
    memory_limit_mb: int = Field(default=256, ge=MIN_MEMORY_LIMIT_MB, le=MAX_MEMORY_LIMIT_MB)
    # F9. `custom` needs the checker file, which can only be uploaded once the problem
    # exists: create with exact/float, upload, then PATCH to custom.
    checker_type: Literal["exact", "float"] = "exact"
    float_epsilon: float = Field(default=1e-6, ge=MIN_FLOAT_EPSILON, le=MAX_FLOAT_EPSILON)
    # F21: empty = not translated
    title_vi: TitleVi = ""
    statement_vi_md: StatementVi = ""
    # F17
    tags: Annotated[list[Tag], Field(max_length=MAX_TAGS), AfterValidator(_clean_tags)] = []
    is_practice: bool = False


class ProblemUpdate(ApiModel):
    """PATCH: only the fields sent are changed. `code` can't change."""

    title: Title | None = None
    statement_md: Annotated[
        str | None, Field(max_length=MAX_STATEMENT_LENGTH), AfterValidator(_clean_optional)
    ] = None
    title_vi: TitleVi | None = None
    statement_vi_md: StatementVi | None = None
    level: Level | None = None
    time_limit_ms: int | None = Field(default=None, ge=MIN_TIME_LIMIT_MS, le=MAX_TIME_LIMIT_MS)
    memory_limit_mb: int | None = Field(
        default=None, ge=MIN_MEMORY_LIMIT_MB, le=MAX_MEMORY_LIMIT_MB
    )
    checker_type: CheckerType | None = None
    float_epsilon: float | None = Field(default=None, ge=MIN_FLOAT_EPSILON, le=MAX_FLOAT_EPSILON)
    tags: Annotated[list[Tag] | None, Field(max_length=MAX_TAGS), AfterValidator(_clean_tags)] = (
        None
    )
    is_practice: bool | None = None


class AdminProblem(ApiModel):
    id: int
    code: str
    title: str
    title_vi: str
    statement_md: str
    statement_vi_md: str
    level: Level
    time_limit_ms: int
    memory_limit_mb: int
    checker_type: CheckerType
    float_epsilon: float
    tags: list[str]
    is_practice: bool


class AdminProblemListItem(ApiModel):
    id: int
    code: str
    title: str
    title_vi: str
    level: Level
    is_practice: bool
    tags: list[str]
    testcase_count: int
    contest_count: int  # contests using it, not counting practice


class AdminContestProblem(ApiModel):
    problem_id: int
    code: str
    title: str
    title_vi: str
    level: Level
    max_points: int
    order_index: int
    testcase_count: int
    submission_count: int


class AdminSubmissionItem(SubmissionListItem):
    username: str
    full_name: str


class ContestProblemUpdate(ApiModel):
    max_points: int | None = Field(default=None, ge=1, le=MAX_POINTS_LIMIT)
    order_index: int | None = Field(default=None, ge=0, le=MAX_ORDER_INDEX)


class ContestProblemCreate(ApiModel):
    problem_id: int = Field(ge=1, le=MAX_ID)
    max_points: int = Field(ge=1, le=MAX_POINTS_LIMIT)
    order_index: int = Field(ge=0, le=MAX_ORDER_INDEX)


class ContestProblemOut(ApiModel):
    contest_id: int
    problem_id: int
    max_points: int
    order_index: int


class TestcaseUploadResponse(ApiModel):
    testcase_count: int


class CheckerUploadResponse(ApiModel):
    size_bytes: int


class RejudgeResponse(ApiModel):
    count: int  # submissions reset to PENDING (PENDING/JUDGING ones are skipped)


class PlagiarismJobCreated(ApiModel):
    job_id: int


class PlagiarismSide(ApiModel):
    submission_id: int
    username: str


class PlagiarismPairOut(ApiModel):
    similarity: float
    a: PlagiarismSide
    b: PlagiarismSide


class PlagiarismReport(ApiModel):
    id: int
    status: Literal["PENDING", "RUNNING", "DONE", "FAILED"]
    error: str | None
    finished_at: UtcDatetime | None
    pairs: list[PlagiarismPairOut]  # highest similarity first
