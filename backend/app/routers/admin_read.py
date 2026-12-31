"""Admin endpoints behind the admin pages: reads, and edits of a contest's problem list."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response

from app.deps import DbSession, require_admin
from app.pagination import PageParams, page_params
from app.params import NO_NUL_PATTERN, IdPath, OptionalIdQuery
from app.schemas import Page
from app.schemas.admin import (
    AdminContest,
    AdminContestProblem,
    AdminProblem,
    AdminProblemListItem,
    AdminSubmissionItem,
    ContestProblemOut,
    ContestProblemUpdate,
)
from app.services import admin_read

ADMIN_PAGE_SIZE = 20
MAX_SEARCH_LENGTH = 100

AdminPageParams = Annotated[PageParams, page_params(ADMIN_PAGE_SIZE)]
SearchQuery = Annotated[str | None, Query(max_length=MAX_SEARCH_LENGTH, pattern=NO_NUL_PATTERN)]

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.get("/problems")
def list_problems(
    db: DbSession, params: AdminPageParams, search: SearchQuery = None
) -> Page[AdminProblemListItem]:
    return admin_read.list_problems(db, search, params)


@router.get("/problems/{problem_id}")
def get_problem(problem_id: IdPath, db: DbSession) -> AdminProblem:
    return admin_read.get_problem(db, problem_id)


@router.get("/contests/{contest_id}")
def get_contest(contest_id: IdPath, db: DbSession) -> AdminContest:
    return admin_read.get_contest(db, contest_id)


@router.get("/contests/{contest_id}/problems")
def list_contest_problems(contest_id: IdPath, db: DbSession) -> list[AdminContestProblem]:
    return admin_read.list_contest_problems(db, contest_id)


@router.patch("/contests/{contest_id}/problems/{problem_id}")
def update_contest_problem(
    contest_id: IdPath, problem_id: IdPath, body: ContestProblemUpdate, db: DbSession
) -> ContestProblemOut:
    return admin_read.update_contest_problem(db, contest_id, problem_id, body)


@router.delete("/contests/{contest_id}/problems/{problem_id}", status_code=204)
def detach_problem(contest_id: IdPath, problem_id: IdPath, db: DbSession) -> Response:
    admin_read.detach_problem(db, contest_id, problem_id)
    return Response(status_code=204)


@router.get("/contests/{contest_id}/submissions")
def list_contest_submissions(
    contest_id: IdPath,
    db: DbSession,
    params: AdminPageParams,
    problem_id: OptionalIdQuery = None,
    status: Annotated[str | None, Query(max_length=10, pattern=NO_NUL_PATTERN)] = None,
    search: SearchQuery = None,
) -> Page[AdminSubmissionItem]:
    return admin_read.list_contest_submissions(db, contest_id, params, problem_id, status, search)
