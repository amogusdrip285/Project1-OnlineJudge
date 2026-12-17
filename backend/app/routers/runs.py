"""F2 run with custom input."""

from fastapi import APIRouter

from app.deps import AppSettings, AuthUser, DbSession
from app.params import IdPath
from app.schemas.runs import RunDetail, RunRequest, RunResponse
from app.services import runs

router = APIRouter(tags=["runs"])


@router.post("/contests/{contest_id}/problems/{problem_id}/run", status_code=201)
def create_run(
    contest_id: IdPath,
    problem_id: IdPath,
    body: RunRequest,
    db: DbSession,
    user: AuthUser,
    settings: AppSettings,
) -> RunResponse:
    return runs.create_run(db, contest_id, problem_id, user, body, settings)


@router.get("/runs/{run_id}")
def get_run(run_id: IdPath, db: DbSession, user: AuthUser) -> RunDetail:
    return runs.get_run(db, run_id, user)
