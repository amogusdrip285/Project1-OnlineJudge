from typing import Annotated, Literal

from pydantic import Field, StringConstraints, field_validator

from app.emails import MAX_EMAIL_LENGTH
from app.schemas import ApiModel
from app.schemas.users import MIN_PASSWORD_LENGTH, check_password_bytes
from app.security import MAX_PASSWORD_BYTES

MAX_USERNAME_LENGTH = 50
MAX_FULL_NAME_LENGTH = 200
NAME = r"^[^\p{C}]+\z"  # no control or invisible formatting characters


class LoginRequest(ApiModel):
    username: str = Field(min_length=1, max_length=MAX_USERNAME_LENGTH)
    password: str = Field(min_length=1)

    @field_validator("password")
    @classmethod
    def _password_fits_bcrypt(cls, value: str) -> str:
        if len(value.encode()) > MAX_PASSWORD_BYTES:
            raise ValueError(f"must be at most {MAX_PASSWORD_BYTES} bytes")
        return value


class UserOut(ApiModel):
    id: int
    username: str
    full_name: str
    role: Literal["student", "admin"]


class LoginResponse(ApiModel):
    token: str
    user: UserOut


class RegisterRequest(ApiModel):
    # Trimmed before the checks; the password is kept exactly as typed.
    username: Annotated[
        str, StringConstraints(strip_whitespace=True, pattern=r"^[A-Za-z0-9_.-]{3,50}\z")
    ]
    full_name: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True, min_length=1, max_length=MAX_FULL_NAME_LENGTH, pattern=NAME
        ),
    ]
    email: Annotated[str, StringConstraints(strip_whitespace=True, max_length=MAX_EMAIL_LENGTH)]
    password: str = Field(min_length=MIN_PASSWORD_LENGTH)

    @field_validator("password")
    @classmethod
    def _fits_bcrypt(cls, value: str) -> str:
        return check_password_bytes(value)
