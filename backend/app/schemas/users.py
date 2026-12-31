"""F6 users, participants and password change; F12 personal stats."""

from typing import Annotated, Literal

from pydantic import Field, field_validator

from app.params import MAX_ID
from app.schemas import ApiModel, UtcDatetime
from app.security import MAX_PASSWORD_BYTES

MIN_PASSWORD_LENGTH = 6
MAX_USER_IDS_PER_REQUEST = 1000


def check_password_bytes(value: str) -> str:
    if len(value.encode()) > MAX_PASSWORD_BYTES:
        raise ValueError(f"must be at most {MAX_PASSWORD_BYTES} bytes")
    if "\x00" in value:
        raise ValueError("must not contain NUL bytes")
    return value


class AdminUserOut(ApiModel):
    id: int
    username: str
    full_name: str
    role: Literal["student", "admin"]
    email: str | None
    created_at: UtcDatetime


class ImportRowError(ApiModel):
    line: int  # line in the file; the header is line 1
    reason: str


class ImportResult(ApiModel):
    created: int
    existing: int
    added_to_contest: int
    errors: list[ImportRowError]


class ParticipantsAdd(ApiModel):
    user_ids: list[Annotated[int, Field(ge=1, le=MAX_ID)]] = Field(
        min_length=1, max_length=MAX_USER_IDS_PER_REQUEST
    )


class ParticipantsAdded(ApiModel):
    added: int  # users that were not participants yet


class ChangePasswordRequest(ApiModel):
    old_password: str = Field(min_length=1)
    new_password: str = Field(min_length=MIN_PASSWORD_LENGTH)

    @field_validator("old_password", "new_password")
    @classmethod
    def _fits_bcrypt(cls, value: str) -> str:
        return check_password_bytes(value)


class ActivityDay(ApiModel):
    date: str  # YYYY-MM-DD in Asia/Ho_Chi_Minh
    count: int


class UserStats(ApiModel):
    solved_count: int
    submission_count: int
    by_verdict: dict[str, int]
    by_language: dict[str, int]
    activity: list[ActivityDay]
