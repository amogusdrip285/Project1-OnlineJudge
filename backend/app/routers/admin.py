"""Admin endpoints (MASTER_PLAN §6.2). Every route requires role `admin` (403 otherwise)."""

from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, UploadFile

from app.deps import AppSettings, DbSession, require_admin
from app.errors import AppError
from app.params import IdPath
from app.schemas.admin import (
    AdminContest,
    AdminProblem,
    CheckerUploadResponse,
    ContestCreate,
    ContestProblemCreate,
    ContestProblemOut,
    ContestUpdate,
    ProblemCreate,
    ProblemUpdate,
    TestcaseUploadResponse,
)
from app.services import admin, admin_edit
from app.services.testcase_storage import MAX_TESTCASES

# Small on purpose: a zip's central directory is parsed before the entry count is checked.
# Note: Starlette buffers the body before this check; a proxy body limit is the real guard.
MAX_ZIP_UPLOAD_BYTES = 10 * 1024 * 1024
MAX_CHECKER_BYTES = 256 * 1024  # testlib.h is in the judge image; the checker itself is small

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.post("/contests", status_code=201)
def create_contest(body: ContestCreate, db: DbSession) -> AdminContest:
    return admin.create_contest(db, body)


@router.post("/problems", status_code=201)
def create_problem(body: ProblemCreate, db: DbSession) -> AdminProblem:
    return admin.create_problem(db, body)


@router.post("/contests/{contest_id}/problems", status_code=201)
def attach_problem(
    contest_id: IdPath, body: ContestProblemCreate, db: DbSession
) -> ContestProblemOut:
    return admin.attach_problem(db, contest_id, body)


def read_capped(upload: UploadFile, limit: int, what: str = "Zip") -> bytes:
    """Read an upload, or 413 FILE_TOO_LARGE when it is over `limit` bytes."""
    data = upload.file.read(limit + 1)
    if len(data) > limit:
        size = f"{limit // (1024 * 1024)} MB" if limit >= 1024 * 1024 else f"{limit // 1024} KB"
        raise AppError(413, "FILE_TOO_LARGE", f"{what} must be at most {size}")
    return data


@router.post("/problems/{problem_id}/testcases", status_code=201)
def upload_testcases(
    problem_id: IdPath,
    file: Annotated[UploadFile, File()],
    db: DbSession,
    settings: AppSettings,
    sample_count: Annotated[int, Form(ge=0, le=MAX_TESTCASES)] = 0,
) -> TestcaseUploadResponse:
    data = read_capped(file, MAX_ZIP_UPLOAD_BYTES)
    return admin.upload_testcases(db, problem_id, data, sample_count, settings.problems_dir)


@router.patch("/contests/{contest_id}")
def update_contest(contest_id: IdPath, body: ContestUpdate, db: DbSession) -> AdminContest:
    return admin_edit.update_contest(db, contest_id, body)


@router.patch("/problems/{problem_id}")
def update_problem(
    problem_id: IdPath, body: ProblemUpdate, db: DbSession, settings: AppSettings
) -> AdminProblem:
    return admin_edit.update_problem(db, problem_id, body, settings.problems_dir)


@router.post("/problems/{problem_id}/checker", status_code=201)
def upload_checker(
    problem_id: IdPath,
    file: Annotated[UploadFile, File()],
    db: DbSession,
    settings: AppSettings,
) -> CheckerUploadResponse:
    """F9: saves `checker.cpp` (testlib compatible). Set `checker_type` to `custom` to use it."""
    data = read_capped(file, MAX_CHECKER_BYTES, "Checker")
    return admin_edit.upload_checker(db, problem_id, data, settings.problems_dir)
