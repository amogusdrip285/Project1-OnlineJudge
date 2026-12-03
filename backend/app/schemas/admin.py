"""Admin request/response models (MASTER_PLAN §6.2 "Admin endpoints")."""

from datetime import UTC, datetime
from typing import Annotated

from pydantic import AfterValidator, Field, model_validator

from app.params import MAX_ID
from app.schemas import ApiModel, UtcDatetime
from app.schemas.problems import Level

CODE_PATTERN = r"^[A-Za-z0-9_-]+$"
MAX_CODE_LENGTH = 50
MAX_TITLE_LENGTH = 200
MAX_DESCRIPTION_LENGTH = 20_000
MAX_STATEMENT_LENGTH = 200_000
MIN_TIME_LIMIT_MS, MAX_TIME_LIMIT_MS = 100, 10_000
MIN_MEMORY_LIMIT_MB, MAX_MEMORY_LIMIT_MB = 16, 1024
MAX_POINTS_LIMIT = 10_000
MAX_ORDER_INDEX = 100_000


def _clean_text(value: str) -> str:
    if "\x00" in value:
        raise ValueError("must not contain NUL bytes")
    return value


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
    str, Field(max_length=MAX_TITLE_LENGTH), AfterValidator(_clean_text), AfterValidator(_not_blank)
]
Timestamp = Annotated[datetime | None, AfterValidator(_assume_utc)]


class ContestCreate(ApiModel):
    code: Code
    title: Title
    description: Annotated[
        str, Field(max_length=MAX_DESCRIPTION_LENGTH), AfterValidator(_clean_text)
    ] = ""
    start_time: Timestamp = None
    end_time: Timestamp = None
    is_public: bool = True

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


class ProblemCreate(ApiModel):
    code: Code
    title: Title
    statement_md: Annotated[
        str, Field(max_length=MAX_STATEMENT_LENGTH), AfterValidator(_clean_text)
    ]
    level: Level
    time_limit_ms: int = Field(default=1000, ge=MIN_TIME_LIMIT_MS, le=MAX_TIME_LIMIT_MS)
    memory_limit_mb: int = Field(default=256, ge=MIN_MEMORY_LIMIT_MB, le=MAX_MEMORY_LIMIT_MB)


class AdminProblem(ApiModel):
    id: int
    code: str
    title: str
    statement_md: str
    level: Level
    time_limit_ms: int
    memory_limit_mb: int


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
