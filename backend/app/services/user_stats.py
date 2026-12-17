"""F12: the current user's personal stats across all contests."""

from datetime import timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.constants import FINAL_STATUSES
from app.models import Submission
from app.schemas.users import ActivityDay, UserStats

ACTIVITY_DAYS = 90
LOCAL_TIMEZONE = "Asia/Ho_Chi_Minh"
AC = "AC"


def _counts_by(db: Session, user_id: int, column, *extra) -> dict[str, int]:
    rows = db.execute(
        select(column, func.count()).where(Submission.user_id == user_id, *extra).group_by(column)
    ).all()
    return {key: count for key, count in rows}


def get_user_stats(db: Session, user_id: int) -> UserStats:
    """`solved_count` = distinct problems with an AC submission. `by_verdict` counts judged
    submissions only (not PENDING/JUDGING). `activity` covers the last 90 local days; days
    without submissions are left out."""
    solved = db.scalar(
        select(func.count(func.distinct(Submission.problem_id))).where(
            Submission.user_id == user_id, Submission.status == AC
        )
    )
    total = db.scalar(select(func.count()).where(Submission.user_id == user_id))
    local_day = func.date(func.timezone(LOCAL_TIMEZONE, Submission.created_at))
    today = func.date(func.timezone(LOCAL_TIMEZONE, func.now()))
    activity_rows = db.execute(
        select(local_day, func.count())
        .where(
            Submission.user_id == user_id,
            local_day > today - timedelta(days=ACTIVITY_DAYS),
        )
        .group_by(local_day)
        .order_by(local_day)
    ).all()
    return UserStats(
        solved_count=solved or 0,
        submission_count=total or 0,
        by_verdict=_counts_by(
            db, user_id, Submission.status, Submission.status.in_(FINAL_STATUSES)
        ),
        by_language=_counts_by(db, user_id, Submission.language),
        activity=[ActivityDay(date=day.isoformat(), count=count) for day, count in activity_rows],
    )
