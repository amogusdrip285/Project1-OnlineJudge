"""F6: create a class of students from a CSV `username,full_name,password`.

Every row is validated first; if any row is wrong nothing is saved (all or nothing) and the
errors are returned by line. Existing usernames are left unchanged and counted as `existing`,
except those that people registered themselves: they are errors.
"""

import csv
import io
import logging
import os
import re
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.errors import AppError
from app.models import Contest, ContestParticipant, User
from app.schemas.users import MIN_PASSWORD_LENGTH, ImportResult, ImportRowError
from app.security import BCRYPT_ROUNDS, MAX_PASSWORD_BYTES, hash_password

logger = logging.getLogger(__name__)

MAX_IMPORT_BYTES = 1024 * 1024
MAX_IMPORT_ROWS = 1000
HEADER = ["username", "full_name", "password"]
USERNAME_PATTERN = re.compile(r"[A-Za-z0-9_.-]{1,50}")  # used with fullmatch
MAX_FULL_NAME_LENGTH = 200
STUDENT_ROLE = "student"
# bcrypt releases the GIL, so hashing a class of passwords in threads is several times faster.
HASH_WORKERS = min(8, os.cpu_count() or 1)


@dataclass(frozen=True)
class ImportRow:
    line: int
    username: str
    full_name: str
    password: str


def _row_error(fields: list[str]) -> str | None:
    if len(fields) != len(HEADER):
        return f"expected {len(HEADER)} fields, got {len(fields)}"
    username, full_name, password = fields
    if not username:
        return "username is empty"
    if not USERNAME_PATTERN.fullmatch(username):
        return "username must be 1-50 characters of A-Z a-z 0-9 _ . -"
    if not full_name.strip():
        return "full_name is empty"
    if len(full_name) > MAX_FULL_NAME_LENGTH or "\x00" in full_name:
        return f"full_name must be at most {MAX_FULL_NAME_LENGTH} characters"
    if len(password) < MIN_PASSWORD_LENGTH:
        return f"password must be at least {MIN_PASSWORD_LENGTH} characters"
    if len(password.encode()) > MAX_PASSWORD_BYTES or "\x00" in password:
        return f"password must be at most {MAX_PASSWORD_BYTES} bytes"
    return None


def _records(text: str) -> Iterator[tuple[int, list[str]]]:
    """(line number, fields) for each non-blank record; the header is line 1."""
    reader = csv.reader(io.StringIO(text, newline=""))
    for fields in reader:
        if any(field.strip() for field in fields):
            # Trim names, but keep the password exactly as typed.
            trimmed = [field.strip() for field in fields[:2]]
            yield reader.line_num, [*trimmed, *fields[2:]]


def parse_user_csv(data: bytes) -> tuple[list[ImportRow], list[ImportRowError]]:
    """Validate the whole file. Raises AppError for file-level problems (encoding, header)."""
    try:
        text = data.decode("utf-8-sig")  # Excel adds a BOM
    except UnicodeDecodeError as exc:
        raise AppError(400, "VALIDATION_ERROR", "The file must be UTF-8 encoded CSV") from exc
    try:
        records = list(_records(text))
    except csv.Error as exc:
        raise AppError(400, "VALIDATION_ERROR", f"Invalid CSV: {exc}") from exc
    if not records or [f.lower() for f in records[0][1]] != HEADER:
        raise AppError(400, "VALIDATION_ERROR", "The first line must be: " + ",".join(HEADER))
    if len(records) - 1 > MAX_IMPORT_ROWS:
        raise AppError(400, "VALIDATION_ERROR", f"Too many rows (max {MAX_IMPORT_ROWS})")

    rows: list[ImportRow] = []
    errors: list[ImportRowError] = []
    seen: dict[str, int] = {}
    for line, fields in records[1:]:
        reason = _row_error(fields)
        if reason is None and fields[0] in seen:
            reason = f"username {fields[0]!r} already appears on line {seen[fields[0]]}"
        if reason is not None:
            errors.append(ImportRowError(line=line, reason=reason))
            continue
        seen[fields[0]] = line
        rows.append(ImportRow(line, *fields))
    if not rows and not errors:
        raise AppError(400, "VALIDATION_ERROR", "The file has no rows")
    return rows, errors


def _hash_all(passwords: list[str], rounds: int) -> list[str]:
    with ThreadPoolExecutor(max_workers=HASH_WORKERS) as pool:
        return list(pool.map(lambda password: hash_password(password, rounds), passwords))


def _self_registered(db: Session, rows: list[ImportRow]) -> list[ImportRowError]:
    """Rows whose username someone took by signing up (F23). That may not be the student meant,
    so they must not enter a private contest just because the name is in the file."""
    taken = dict(
        db.execute(
            select(User.username, User.email).where(
                User.username.in_([row.username for row in rows]), User.email_key.is_not(None)
            )
        ).all()
    )
    return [
        ImportRowError(
            line=row.line,
            reason=f"username {row.username!r} was registered by {taken[row.username]}; remove the "
            "row and add this person under Participants, or choose another username",
        )
        for row in rows
        if row.username in taken
    ]


def import_users(
    db: Session, data: bytes, contest_id: int | None, rounds: int = BCRYPT_ROUNDS
) -> ImportResult:
    if contest_id is not None and db.get(Contest, contest_id) is None:
        raise AppError(404, "NOT_FOUND", "Contest not found")
    rows, errors = parse_user_csv(data)
    if errors:
        return ImportResult(created=0, existing=0, added_to_contest=0, errors=errors)

    usernames = [row.username for row in rows]
    errors = _self_registered(db, rows)
    if errors:
        return ImportResult(created=0, existing=0, added_to_contest=0, errors=errors)
    existing = dict(
        db.execute(select(User.username, User.id).where(User.username.in_(usernames))).all()
    )
    new_rows = [row for row in rows if row.username not in existing]
    hashes = _hash_all([row.password for row in new_rows], rounds)
    new_users = [
        User(username=row.username, full_name=row.full_name, password_hash=h, role=STUDENT_ROLE)
        for row, h in zip(new_rows, hashes, strict=True)
    ]
    db.add_all(new_users)
    db.flush()

    added = 0
    if contest_id is not None:
        user_ids = [*existing.values(), *(user.id for user in new_users)]
        added = add_participants(db, contest_id, user_ids)
    db.commit()  # the unique index on username turns a concurrent duplicate into a 409
    logger.info("Imported users: %d created, %d existing", len(new_users), len(existing))
    return ImportResult(
        created=len(new_users), existing=len(existing), added_to_contest=added, errors=[]
    )


def add_participants(db: Session, contest_id: int, user_ids: list[int]) -> int:
    """Insert (contest, user) pairs that don't exist yet; returns how many were new."""
    if not user_ids:
        return 0
    inserted = db.scalars(
        insert(ContestParticipant)
        .values([{"contest_id": contest_id, "user_id": uid} for uid in sorted(set(user_ids))])
        .on_conflict_do_nothing()
        .returning(ContestParticipant.user_id)
    ).all()
    return len(inserted)
