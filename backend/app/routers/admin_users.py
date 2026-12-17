"""F6 admin: users list, CSV import and contest participants."""

from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, Query, Response, UploadFile

from app.deps import DbSession, require_admin
from app.pagination import PageParams, page_params
from app.params import MAX_ID, NO_NUL_PATTERN, IdPath
from app.routers.admin import read_capped
from app.schemas import Page
from app.schemas.users import AdminUserOut, ImportResult, ParticipantsAdd, ParticipantsAdded
from app.services import user_import, users

USER_PAGE_SIZE = 20
MAX_SEARCH_LENGTH = 100

UserPageParams = Annotated[PageParams, page_params(USER_PAGE_SIZE)]

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.get("/users")
def list_users(
    db: DbSession,
    params: UserPageParams,
    search: Annotated[
        str | None, Query(max_length=MAX_SEARCH_LENGTH, pattern=NO_NUL_PATTERN)
    ] = None,
) -> Page[AdminUserOut]:
    return users.list_users(db, search, params)


@router.post("/users/import")
def import_users(
    file: Annotated[UploadFile, File()],
    db: DbSession,
    contest_id: Annotated[int | None, Form(ge=1, le=MAX_ID)] = None,
) -> ImportResult:
    """CSV `username,full_name,password`. All or nothing: if any row is wrong, nothing is
    saved and `errors` lists every bad line (the counts are then 0)."""
    data = read_capped(file, user_import.MAX_IMPORT_BYTES, "CSV file")
    return user_import.import_users(db, data, contest_id)


@router.get("/contests/{contest_id}/participants")
def list_participants(
    contest_id: IdPath, db: DbSession, params: UserPageParams
) -> Page[AdminUserOut]:
    return users.list_participants(db, contest_id, params)


@router.post("/contests/{contest_id}/participants")
def add_participants(contest_id: IdPath, body: ParticipantsAdd, db: DbSession) -> ParticipantsAdded:
    return users.add_contest_participants(db, contest_id, body.user_ids)


@router.delete("/contests/{contest_id}/participants/{user_id}", status_code=204)
def remove_participant(contest_id: IdPath, user_id: IdPath, db: DbSession) -> Response:
    users.remove_contest_participant(db, contest_id, user_id)
    return Response(status_code=204)
