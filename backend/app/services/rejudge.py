"""F7 rejudge: the one place the backend changes a submission's status (FEATURES §3).

In one transaction: delete the per-test results, then reset the submission to PENDING with
empty result columns. Submissions that are PENDING/JUDGING are skipped: the judge owns them.
The judge needs no changes; it simply picks the rows up again.
"""

import logging

from sqlalchemy import ColumnElement, delete, select, update
from sqlalchemy.orm import Session

from app.constants import FINAL_STATUSES
from app.errors import AppError
from app.models import ContestProblem, Submission, SubmissionResult

logger = logging.getLogger(__name__)

_RESET_VALUES = {
    "status": "PENDING",
    "score": 0,
    "tests_passed": 0,
    "tests_total": 0,
    "time_ms": None,
    "memory_kb": None,
    "compile_output": None,
    "judging_started_at": None,
    "judged_at": None,
}


def _reset(db: Session, condition: ColumnElement[bool]) -> int:
    """Reset every final submission matching `condition`; returns how many were reset."""
    final = condition & Submission.status.in_(FINAL_STATUSES)
    # Lock the rows first, so a concurrent rejudge of the same rows waits instead of racing.
    ids = db.scalars(select(Submission.id).where(final).with_for_update()).all()
    if not ids:
        db.commit()
        return 0
    db.execute(delete(SubmissionResult).where(SubmissionResult.submission_id.in_(ids)))
    db.execute(
        update(Submission)
        .where(Submission.id.in_(ids), Submission.status.in_(FINAL_STATUSES))
        .values(**_RESET_VALUES)
    )
    db.commit()
    return len(ids)


def rejudge_submission(db: Session, submission_id: int) -> int:
    if db.get(Submission, submission_id) is None:
        raise AppError(404, "NOT_FOUND", "Submission not found")
    count = _reset(db, Submission.id == submission_id)
    logger.info("Rejudge submission %s: %d reset", submission_id, count)
    return count


def rejudge_problem(db: Session, contest_id: int, problem_id: int) -> int:
    if db.get(ContestProblem, (contest_id, problem_id)) is None:
        raise AppError(404, "NOT_FOUND", "Problem not found in this contest")
    count = _reset(
        db, (Submission.contest_id == contest_id) & (Submission.problem_id == problem_id)
    )
    logger.info("Rejudge contest %s problem %s: %d reset", contest_id, problem_id, count)
    return count
