"""Checks shared by submit and run (F2): language, source size and per-user cooldowns."""

import math

from sqlalchemy import func, select
from sqlalchemy.orm import InstrumentedAttribute, Session

from app.constants import LANGUAGES
from app.errors import AppError
from app.models import User


def validate_source(language: str, source_code: str, max_bytes: int) -> None:
    if language not in LANGUAGES:
        allowed = ", ".join(LANGUAGES)
        raise AppError(400, "VALIDATION_ERROR", f"language: must be one of {allowed}")
    if not source_code.strip():
        raise AppError(400, "VALIDATION_ERROR", "source_code: must not be empty")
    if len(source_code.encode()) > max_bytes:
        raise AppError(
            413, "SOURCE_TOO_LARGE", f"Source code is too large (max {max_bytes // 1024} KB)"
        )


def enforce_cooldown(
    db: Session,
    user_id: int,
    created_at: InstrumentedAttribute,
    owner_id: InstrumentedAttribute,
    cooldown_seconds: int,
    action: str,
) -> None:
    """429 if the user's newest row (by `created_at`, owned via `owner_id`) is too recent.

    Locks the user's row first, so two parallel requests can't both pass the check.
    """
    db.execute(select(User.id).where(User.id == user_id).with_for_update())
    elapsed = db.scalar(
        select(func.extract("epoch", func.now() - func.max(created_at))).where(owner_id == user_id)
    )
    if elapsed is None:
        return
    remaining = cooldown_seconds - float(elapsed)
    if remaining > 0:
        seconds = max(1, math.ceil(remaining))
        raise AppError(429, "RATE_LIMITED", f"Please wait {seconds} s before {action} again")
