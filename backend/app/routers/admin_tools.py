"""Admin contest tools: CSV export (F5), rejudge (F7), plagiarism (F11), announcements (F13)."""

from fastapi import APIRouter, Depends, Response

from app.deps import DbSession, require_admin
from app.params import IdPath
from app.schemas.admin import PlagiarismJobCreated, PlagiarismReport, RejudgeResponse
from app.schemas.announcements import AnnouncementCreate, AnnouncementOut
from app.services import announcements, export, plagiarism, rejudge

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.get(
    "/contests/{contest_id}/export.csv",
    response_class=Response,
    responses={200: {"content": {"text/csv": {}}}},
)
def export_scores(contest_id: IdPath, db: DbSession) -> Response:
    filename, content = export.export_scores_csv(db, contest_id)
    return Response(
        content=content.encode("utf-8"),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.post("/submissions/{submission_id}/rejudge", status_code=202)
def rejudge_submission(submission_id: IdPath, db: DbSession) -> RejudgeResponse:
    return RejudgeResponse(count=rejudge.rejudge_submission(db, submission_id))


@router.post("/contests/{contest_id}/problems/{problem_id}/rejudge", status_code=202)
def rejudge_problem(contest_id: IdPath, problem_id: IdPath, db: DbSession) -> RejudgeResponse:
    return RejudgeResponse(count=rejudge.rejudge_problem(db, contest_id, problem_id))


@router.post("/contests/{contest_id}/problems/{problem_id}/plagiarism", status_code=202)
def start_plagiarism(contest_id: IdPath, problem_id: IdPath, db: DbSession) -> PlagiarismJobCreated:
    return plagiarism.create_job(db, contest_id, problem_id)


@router.get("/plagiarism/{job_id}")
def plagiarism_report(job_id: IdPath, db: DbSession) -> PlagiarismReport:
    return plagiarism.get_report(db, job_id)


@router.post("/contests/{contest_id}/announcements", status_code=201)
def create_announcement(
    contest_id: IdPath, body: AnnouncementCreate, db: DbSession
) -> AnnouncementOut:
    return announcements.create_announcement(db, contest_id, body)


@router.delete("/announcements/{announcement_id}", status_code=204)
def delete_announcement(announcement_id: IdPath, db: DbSession) -> Response:
    announcements.delete_announcement(db, announcement_id)
    return Response(status_code=204)
