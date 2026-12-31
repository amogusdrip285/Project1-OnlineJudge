"""F23: a visitor creates their own student account. One mailbox = one account."""

import logging

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.emails import is_valid_email, mailbox_key
from app.errors import AppError
from app.models import User
from app.schemas.auth import RegisterRequest
from app.security import BCRYPT_ROUNDS, hash_password
from app.services.user_import import STUDENT_ROLE

logger = logging.getLogger(__name__)


def _username_taken() -> AppError:
    return AppError(409, "USERNAME_TAKEN", "This username is taken")


def _email_taken() -> AppError:
    return AppError(409, "EMAIL_TAKEN", "This email already has an account")


def register(db: Session, body: RegisterRequest, rounds: int = BCRYPT_ROUNDS) -> User:
    if not is_valid_email(body.email):
        raise AppError(400, "EMAIL_INVALID", "email: not a valid email address")
    key = mailbox_key(body.email)
    # "Admin" next to "admin" would let someone pose as another user.
    same_name = func.lower(User.username) == body.username.lower()
    if db.scalar(select(User.id).where(same_name).limit(1)) is not None:
        raise _username_taken()
    if db.scalar(select(User.id).where(User.email_key == key)) is not None:
        raise _email_taken()
    user = User(
        username=body.username,
        full_name=body.full_name,
        password_hash=hash_password(body.password, rounds),
        role=STUDENT_ROLE,
        email=body.email,
        email_key=key,
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError as error:  # someone else registered it since the checks above
        db.rollback()
        constraint = getattr(getattr(error.orig, "diag", None), "constraint_name", None) or ""
        if constraint == "uq_users_email_key":
            raise _email_taken() from error
        if constraint == "uq_users_username":
            raise _username_taken() from error
        raise
    logger.info("User %s registered", user.id)
    return user
