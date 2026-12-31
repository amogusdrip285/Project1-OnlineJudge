"""F17 practice mode ("Learning")."""

from typing import Annotated

from fastapi import APIRouter, Query

from app.deps import AuthUser, DbSession
from app.pagination import PageParams, page_params
from app.params import NO_NUL_PATTERN
from app.schemas.practice import PracticePage
from app.schemas.problems import Level
from app.services import practice

PRACTICE_PAGE_SIZE = 20
MAX_FILTER_LENGTH = 100

FilterQuery = Annotated[str | None, Query(max_length=MAX_FILTER_LENGTH, pattern=NO_NUL_PATTERN)]

router = APIRouter(prefix="/practice", tags=["practice"])


@router.get("/problems")
def list_practice_problems(
    db: DbSession,
    user: AuthUser,
    params: Annotated[PageParams, page_params(PRACTICE_PAGE_SIZE)],
    tag: FilterQuery = None,
    level: Level | None = None,
    search: FilterQuery = None,
) -> PracticePage:
    return practice.list_practice_problems(db, user, params, tag, level, search)
