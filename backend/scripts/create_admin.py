"""Create an admin account, or set a new password for any account (e.g. a forgotten one).

The first admin of a real installation is made with this: the demo seed is refused there.
The password is asked for, never passed as an argument, so it stays out of the shell history.

    python -m scripts.create_admin teacher1 --name "Nguyen Van A"
    python -m scripts.create_admin 20261234 --reset
"""

import argparse
import getpass

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import User
from app.schemas.users import MIN_PASSWORD_LENGTH
from app.security import BCRYPT_ROUNDS, MAX_PASSWORD_BYTES, hash_password
from app.services.user_import import USERNAME_PATTERN


def set_account(
    db: Session,
    username: str,
    password: str,
    *,
    full_name: str | None = None,
    reset: bool = False,
    rounds: int = BCRYPT_ROUNDS,
) -> str:
    """Do the change and describe it. Raises ValueError with the reason if it can't be done."""
    if len(password) < MIN_PASSWORD_LENGTH or len(password.encode()) > MAX_PASSWORD_BYTES:
        raise ValueError(
            f"The password needs {MIN_PASSWORD_LENGTH} characters to {MAX_PASSWORD_BYTES} bytes"
        )
    user = db.scalar(select(User).where(User.username == username))
    if reset:
        if user is None:
            raise ValueError(f"There is no user {username!r}")
        user.password_hash = hash_password(password, rounds)
        return f"New password set for {username} ({user.role})"
    if user is not None:
        raise ValueError(f"{username!r} exists already; use --reset to set a new password")
    if not USERNAME_PATTERN.fullmatch(username):
        raise ValueError("A username has 1-50 letters, digits, '_', '.' or '-'")
    db.add(
        User(
            username=username,
            password_hash=hash_password(password, rounds),
            full_name=(full_name or "").strip() or username,
            role="admin",
        )
    )
    return f"Admin {username} created"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("username")
    parser.add_argument("--name", help="full name shown in the app")
    parser.add_argument("--reset", action="store_true", help="set a new password instead")
    args = parser.parse_args()
    password = getpass.getpass("Password: ")
    if getpass.getpass("Repeat password: ") != password:
        raise SystemExit("The two passwords are different")
    with SessionLocal() as db:
        try:
            message = set_account(
                db, args.username, password, full_name=args.name, reset=args.reset
            )
        except ValueError as error:
            raise SystemExit(str(error)) from None
        db.commit()
    print(message)


if __name__ == "__main__":
    main()
