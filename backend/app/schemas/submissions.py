from pydantic import Field, field_validator

from app.schemas import ApiModel, UtcDatetime

# Parse-time cap far above MAX_SOURCE_BYTES, only to reject absurd bodies early. The real,
# configurable limit (413) is checked in the service after the 404 checks.
SOURCE_PARSE_MAX_CHARS = 1_000_000


class SubmitRequest(ApiModel):
    # Language and size are checked in the service, after the 404 checks
    # (WEEK2_PLAN §2.2 "Order of checks").
    language: str = Field(max_length=32)
    source_code: str = Field(max_length=SOURCE_PARSE_MAX_CHARS)

    @field_validator("language", "source_code")
    @classmethod
    def _no_nul_bytes(cls, value: str) -> str:
        if "\x00" in value:
            raise ValueError("must not contain NUL bytes")
        return value


class SubmitResponse(ApiModel):
    submission_id: int
    status: str


class SubmissionListItem(ApiModel):
    id: int
    problem_id: int
    problem_title: str
    problem_title_vi: str
    language: str
    status: str
    score: int
    max_points: int
    tests_passed: int
    tests_total: int
    time_ms: int | None
    memory_kb: int | None
    created_at: UtcDatetime


class MySubmissionItem(SubmissionListItem):
    """F22: one row of the user's history over all contests."""

    contest_id: int
    contest_code: str
    contest_title: str


class ProblemSubmissionItem(ApiModel):
    """F22: one row of a problem's public results. Never carries source code."""

    id: int
    username: str
    full_name: str
    language: str
    status: str
    score: int
    max_points: int
    tests_passed: int
    tests_total: int
    time_ms: int | None
    memory_kb: int | None
    created_at: UtcDatetime
    can_open: bool  # own submission, or the reader is an admin


class FastestSolution(ApiModel):
    username: str
    full_name: str
    language: str
    time_ms: int
    memory_kb: int | None


class ProblemStats(ApiModel):
    submission_count: int
    solved_count: int
    attempted_count: int
    by_verdict: dict[str, int]
    fastest: list[FastestSolution]


class SampleResult(ApiModel):
    """F10. Each part is cut to 4 KB; a part is null if its file can't be read or the judge
    stored no output (e.g. an older submission)."""

    input: str | None
    expected: str | None
    output: str | None


class TestResultOut(ApiModel):
    order_index: int
    verdict: str
    time_ms: int
    memory_kb: int
    is_sample: bool  # F10
    sample: SampleResult | None  # F10: null for hidden tests


class SubmissionDetail(ApiModel):
    id: int
    contest_id: int
    problem_id: int
    problem_title: str
    problem_title_vi: str
    language: str
    source_code: str
    status: str
    score: int
    max_points: int
    tests_passed: int
    tests_total: int
    time_ms: int | None
    memory_kb: int | None
    compile_output: str | None
    username: str
    full_name: str
    created_at: UtcDatetime
    judged_at: UtcDatetime | None
    results: list[TestResultOut]
