"""F11: the backend queues plagiarism jobs and reads the report. The judge (B) does the
comparing and writes status and pairs (FEATURES §3 column ownership)."""

import logging

from sqlalchemy import select
from sqlalchemy.orm import Session, aliased

from app.errors import AppError
from app.models import ContestProblem, PlagiarismJob, PlagiarismPair, Submission, User
from app.schemas.admin import (
    PlagiarismJobCreated,
    PlagiarismPairOut,
    PlagiarismReport,
    PlagiarismSide,
)

logger = logging.getLogger(__name__)

UNFINISHED = ("PENDING", "RUNNING")


def create_job(db: Session, contest_id: int, problem_id: int) -> PlagiarismJobCreated:
    if db.get(ContestProblem, (contest_id, problem_id)) is None:
        raise AppError(404, "NOT_FOUND", "Problem not found in this contest")
    # Clicking twice shouldn't queue the same work twice: reuse an unfinished job.
    running = db.scalar(
        select(PlagiarismJob.id).where(
            PlagiarismJob.contest_id == contest_id,
            PlagiarismJob.problem_id == problem_id,
            PlagiarismJob.status.in_(UNFINISHED),
        )
    )
    if running is not None:
        return PlagiarismJobCreated(job_id=running)
    job = PlagiarismJob(contest_id=contest_id, problem_id=problem_id, status="PENDING")
    db.add(job)
    db.commit()
    logger.info("Queued plagiarism job %s (contest %s, problem %s)", job.id, contest_id, problem_id)
    return PlagiarismJobCreated(job_id=job.id)


def get_report(db: Session, job_id: int) -> PlagiarismReport:
    job = db.get(PlagiarismJob, job_id)
    if job is None:
        raise AppError(404, "NOT_FOUND", "Plagiarism job not found")
    sub_a, sub_b = aliased(Submission), aliased(Submission)
    user_a, user_b = aliased(User), aliased(User)
    rows = db.execute(
        select(PlagiarismPair, user_a.username, user_b.username)
        .join(sub_a, sub_a.id == PlagiarismPair.submission_a)
        .join(sub_b, sub_b.id == PlagiarismPair.submission_b)
        .join(user_a, user_a.id == sub_a.user_id)
        .join(user_b, user_b.id == sub_b.user_id)
        .where(PlagiarismPair.job_id == job_id)
        .order_by(
            PlagiarismPair.similarity.desc(),
            PlagiarismPair.submission_a,
            PlagiarismPair.submission_b,
        )
    ).all()
    return PlagiarismReport(
        id=job.id,
        status=job.status,
        error=job.error,
        finished_at=job.finished_at,
        pairs=[
            PlagiarismPairOut(
                similarity=round(pair.similarity, 4),
                a=PlagiarismSide(submission_id=pair.submission_a, username=name_a),
                b=PlagiarismSide(submission_id=pair.submission_b, username=name_b),
            )
            for pair, name_a, name_b in rows
        ],
    )
