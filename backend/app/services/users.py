"""F6: admin user list, contest participants, and changing one's own password."""

import logging

from sqlalchemy import delete, func, or_, select
from sqlalchemy.orm import Session

from app.deps import CurrentUser
from app.errors import AppError
from app.models import Contest, ContestParticipant, User
from app.pagination import PageParams
from app.schemas import Page
from app.schemas.users import AdminUserOut, ChangePasswordRequest, ParticipantsAdded
from app.security import hash_password, verify_password
from app.services.problems import LIKE_ESCAPE, like_pattern
from app.services.user_import import add_participants

logger = logging.getLogger(__name__)


def _page_of_users(db: Session, query, params: PageParams) -> Page[AdminUserOut]:
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    users = db.scalars(query.order_by(User.username).offset(params.offset).limit(params.size)).all()
    return Page(
        items=[AdminUserOut.model_validate(user) for user in users],
        page=params.page,
        size=params.size,
        total=total,
    )


def list_users(db: Session, search: str | None, params: PageParams) -> Page[AdminUserOut]:
    query = select(User)
    term = (search or "").strip()
    if term:
        pattern = like_pattern(term)
        query = query.where(
            or_(
                User.username.ilike(pattern, escape=LIKE_ESCAPE),
                User.full_name.ilike(pattern, escape=LIKE_ESCAPE),
                User.email.ilike(pattern, escape=LIKE_ESCAPE),
            )
        )
    return _page_of_users(db, query, params)


def _require_contest(db: Session, contest_id: int) -> None:
    if db.get(Contest, contest_id) is None:
        raise AppError(404, "NOT_FOUND", "Contest not found")


def list_participants(db: Session, contest_id: int, params: PageParams) -> Page[AdminUserOut]:
    _require_contest(db, contest_id)
    query = (
        select(User)
        .join(ContestParticipant, ContestParticipant.user_id == User.id)
        .where(ContestParticipant.contest_id == contest_id)
    )
    return _page_of_users(db, query, params)


def add_contest_participants(
    db: Session, contest_id: int, user_ids: list[int]
) -> ParticipantsAdded:
    _require_contest(db, contest_id)
    wanted = set(user_ids)
    found = set(db.scalars(select(User.id).where(User.id.in_(wanted))).all())
    missing = sorted(wanted - found)
    if missing:
        shown = ", ".join(str(uid) for uid in missing[:10])
        raise AppError(404, "NOT_FOUND", f"Unknown user ids: {shown}")
    added = add_participants(db, contest_id, sorted(wanted))
    db.commit()
    return ParticipantsAdded(added=added)


def remove_contest_participant(db: Session, contest_id: int, user_id: int) -> None:
    _require_contest(db, contest_id)
    result = db.execute(
        delete(ContestParticipant).where(
            ContestParticipant.contest_id == contest_id, ContestParticipant.user_id == user_id
        )
    )
    if result.rowcount == 0:
        db.rollback()
        raise AppError(404, "NOT_FOUND", "User is not a participant of this contest")
    db.commit()


def change_password(db: Session, user: CurrentUser, body: ChangePasswordRequest) -> None:
    account = db.get(User, user.id)
    # 400 rather than 401: a 401 would make the frontend log the user out.
    if account is None or not verify_password(body.old_password, account.password_hash):
        raise AppError(400, "VALIDATION_ERROR", "old_password: incorrect password")
    account.password_hash = hash_password(body.new_password)
    db.commit()
    logger.info("User %s changed their password", user.id)
