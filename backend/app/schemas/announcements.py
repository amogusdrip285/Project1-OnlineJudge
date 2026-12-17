"""F13 contest announcements."""

from typing import Annotated

from pydantic import AfterValidator, Field

from app.schemas import ApiModel, UtcDatetime
from app.schemas.admin import MAX_DESCRIPTION_LENGTH, Title, clean_text


class AnnouncementCreate(ApiModel):
    title: Title
    body_md: Annotated[
        str, Field(min_length=1, max_length=MAX_DESCRIPTION_LENGTH), AfterValidator(clean_text)
    ]


class AnnouncementOut(ApiModel):
    id: int
    title: str
    body_md: str
    created_at: UtcDatetime
