"""F2 run with custom input (FEATURES §4 F2)."""

from typing import Literal

from pydantic import Field, field_validator

from app.schemas import ApiModel, UtcDatetime
from app.schemas.submissions import SOURCE_PARSE_MAX_CHARS

RunStatus = Literal["PENDING", "JUDGING", "DONE", "CE", "SE"]
RunVerdict = Literal["OK", "TLE", "MLE", "RE"]


class RunRequest(ApiModel):
    # Language and sizes are checked in the service, after the 404 and contest-time checks.
    language: str = Field(max_length=32)
    source_code: str = Field(max_length=SOURCE_PARSE_MAX_CHARS)
    input: str = Field(default="", max_length=SOURCE_PARSE_MAX_CHARS)

    @field_validator("language", "source_code", "input")
    @classmethod
    def _no_nul_bytes(cls, value: str) -> str:
        if "\x00" in value:
            raise ValueError("must not contain NUL bytes")
        return value


class RunResponse(ApiModel):
    run_id: int
    status: RunStatus


class RunDetail(ApiModel):
    id: int
    status: RunStatus
    verdict: RunVerdict | None  # set when status is DONE
    stdout: str | None
    stderr: str | None
    compile_output: str | None
    time_ms: int | None
    memory_kb: int | None
    created_at: UtcDatetime
