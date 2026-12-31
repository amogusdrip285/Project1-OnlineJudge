"""Student-facing contest, problem and submission endpoints (MASTER_PLAN §6.2)."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session, sessionmaker

from app.constants import LANGUAGES, SUBMISSION_STATUSES
from app.db import get_session_factory
from app.deps import AppSettings, AuthUser, DbSession
from app.pagination import PageParams, page_params
from app.params import NO_NUL_PATTERN, IdPath, OptionalIdQuery
from app.schemas import Page
from app.schemas.announcements import AnnouncementOut
from app.schemas.contests import ContestDetail, ContestListItem
from app.schemas.leaderboard import LeaderboardPage
from app.schemas.problems import ProblemDetail, ProblemPage
from app.schemas.submissions import (
    MySubmissionItem,
    ProblemStats,
    ProblemSubmissionItem,
    SubmissionDetail,
    SubmissionListItem,
    SubmitRequest,
    SubmitResponse,
)
from app.services import (
    announcements,
    contests,
    leaderboard,
    live,
    problem_results,
    problems,
    submissions,
)

CONTEST_PAGE_SIZE = 5
PROBLEM_PAGE_SIZE = 5
SUBMISSION_PAGE_SIZE = 10
LEADERBOARD_PAGE_SIZE = 50
MAX_SEARCH_LENGTH = 100

SearchQuery = Annotated[str | None, Query(max_length=MAX_SEARCH_LENGTH, pattern=NO_NUL_PATTERN)]
StatusQuery = Annotated[Literal[SUBMISSION_STATUSES] | None, Query()]
LanguageQuery = Annotated[Literal[LANGUAGES] | None, Query()]
ContestPageParams = Annotated[PageParams, page_params(CONTEST_PAGE_SIZE)]
ProblemPageParams = Annotated[PageParams, page_params(PROBLEM_PAGE_SIZE)]
SubmissionPageParams = Annotated[PageParams, page_params(SUBMISSION_PAGE_SIZE)]
LeaderboardPageParams = Annotated[PageParams, page_params(LEADERBOARD_PAGE_SIZE)]

router = APIRouter(tags=["contests"])


@router.get("/contests")
def list_contests(
    db: DbSession, user: AuthUser, params: ContestPageParams
) -> Page[ContestListItem]:
    return contests.list_contests(db, user, params)


@router.get("/contests/{contest_id}")
def get_contest(contest_id: IdPath, db: DbSession, user: AuthUser) -> ContestDetail:
    return contests.get_contest(db, contest_id, user)


@router.get("/contests/{contest_id}/problems")
def list_problems(
    contest_id: IdPath,
    db: DbSession,
    user: AuthUser,
    params: ProblemPageParams,
    search: SearchQuery = None,
) -> ProblemPage:
    return problems.list_problems(db, contest_id, user, search, params)


@router.get("/contests/{contest_id}/problems/{problem_id}")
def get_problem(
    contest_id: IdPath, problem_id: IdPath, db: DbSession, user: AuthUser, settings: AppSettings
) -> ProblemDetail:
    return problems.get_problem_detail(db, contest_id, problem_id, user, settings.problems_dir)


@router.post("/contests/{contest_id}/problems/{problem_id}/submit", status_code=201)
def submit(
    contest_id: IdPath,
    problem_id: IdPath,
    body: SubmitRequest,
    db: DbSession,
    user: AuthUser,
    settings: AppSettings,
) -> SubmitResponse:
    return submissions.submit(
        db, contest_id, problem_id, user, body.language, body.source_code, settings
    )


@router.get("/contests/{contest_id}/submissions")
def list_submissions(
    contest_id: IdPath,
    db: DbSession,
    user: AuthUser,
    params: SubmissionPageParams,
    problem_id: OptionalIdQuery = None,
    user_id: OptionalIdQuery = None,
) -> Page[SubmissionListItem]:
    return submissions.list_submissions(db, contest_id, user, params, problem_id, user_id)


@router.get("/contests/{contest_id}/problems/{problem_id}/stats")
def get_problem_stats(
    contest_id: IdPath, problem_id: IdPath, db: DbSession, user: AuthUser
) -> ProblemStats:
    return problem_results.get_problem_stats(db, contest_id, problem_id, user)


@router.get("/contests/{contest_id}/problems/{problem_id}/submissions")
def list_problem_submissions(
    contest_id: IdPath,
    problem_id: IdPath,
    db: DbSession,
    user: AuthUser,
    params: SubmissionPageParams,
    status: StatusQuery = None,
) -> Page[ProblemSubmissionItem]:
    """F22: everyone's results on one problem, without source code."""
    return problem_results.list_problem_submissions(
        db, contest_id, problem_id, user, params, status
    )


@router.get("/submissions")
def list_my_submissions(
    db: DbSession,
    user: AuthUser,
    params: SubmissionPageParams,
    status: StatusQuery = None,
    language: LanguageQuery = None,
    search: SearchQuery = None,
) -> Page[MySubmissionItem]:
    """F22: the current user's submissions everywhere."""
    return submissions.list_my_submissions(db, user, params, status, language, search)


@router.get("/submissions/{submission_id}")
def get_submission(
    submission_id: IdPath, db: DbSession, user: AuthUser, settings: AppSettings
) -> SubmissionDetail:
    return submissions.get_submission(db, submission_id, user, settings.problems_dir)


@router.get(
    "/submissions/{submission_id}/events",
    response_class=StreamingResponse,
    responses={200: {"content": {"text/event-stream": {}}}},
)
def submission_events(
    submission_id: IdPath,
    db: DbSession,
    user: AuthUser,
    sessions: Annotated[sessionmaker[Session], Depends(get_session_factory)],
) -> StreamingResponse:
    """F18: a `status` event for every change until the submission is judged."""
    submissions.ensure_can_read(db, submission_id, user)
    db.commit()  # gives the connection back now; the request's session lives as long as the stream
    return StreamingResponse(
        live.submission_events(sessions, submission_id),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@router.get("/contests/{contest_id}/leaderboard")
def get_leaderboard(
    contest_id: IdPath, db: DbSession, user: AuthUser, params: LeaderboardPageParams
) -> LeaderboardPage:
    return leaderboard.get_leaderboard(db, contest_id, user, params)


@router.get("/contests/{contest_id}/announcements")
def list_announcements(contest_id: IdPath, db: DbSession, user: AuthUser) -> list[AnnouncementOut]:
    return announcements.list_announcements(db, contest_id, user)
