"""F13: announcements the teacher posts on a contest."""

import logging

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.deps import CurrentUser
from app.errors import AppError
from app.models import Announcement, Contest
from app.schemas.announcements import AnnouncementCreate, AnnouncementOut
from app.services.contests import get_visible_contest

logger = logging.getLogger(__name__)


def list_announcements(db: Session, contest_id: int, user: CurrentUser) -> list[AnnouncementOut]:
    """Newest first. Not paginated: a contest has a handful of announcements."""
    get_visible_contest(db, contest_id, user)
    rows = db.scalars(
        select(Announcement)
        .where(Announcement.contest_id == contest_id)
        .order_by(Announcement.created_at.desc(), Announcement.id.desc())
    ).all()
    return [AnnouncementOut.model_validate(row) for row in rows]


def create_announcement(db: Session, contest_id: int, body: AnnouncementCreate) -> AnnouncementOut:
    if db.get(Contest, contest_id) is None:
        raise AppError(404, "NOT_FOUND", "Contest not found")
    announcement = Announcement(contest_id=contest_id, **body.model_dump())
    db.add(announcement)
    db.commit()
    logger.info("Announcement %s posted on contest %s", announcement.id, contest_id)
    return AnnouncementOut.model_validate(announcement)


def delete_announcement(db: Session, announcement_id: int) -> None:
    announcement = db.get(Announcement, announcement_id)
    if announcement is None:
        raise AppError(404, "NOT_FOUND", "Announcement not found")
    db.delete(announcement)
    db.commit()
