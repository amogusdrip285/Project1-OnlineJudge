"""scripts/create_admin.py against the test DB."""

import pytest
from sqlalchemy import select

from app.models import User
from app.security import verify_password
from scripts.create_admin import set_account
from tests.factories import FAST_BCRYPT_ROUNDS, make_user


def _user(db, username: str) -> User | None:
    return db.scalar(select(User).where(User.username == username))


def test_creates_an_admin(db):
    set_account(db, "teacher1", "secret-1", full_name=" Cô Lan ", rounds=FAST_BCRYPT_ROUNDS)
    user = _user(db, "teacher1")
    assert (user.role, user.full_name) == ("admin", "Cô Lan")
    assert verify_password("secret-1", user.password_hash)


def test_reset_changes_only_the_password(db):
    make_user(db, username="pupil", role="student")
    set_account(db, "pupil", "new-secret", reset=True, rounds=FAST_BCRYPT_ROUNDS)
    user = _user(db, "pupil")
    assert user.role == "student"
    assert verify_password("new-secret", user.password_hash)


@pytest.mark.parametrize(
    ("username", "password", "reset", "reason"),
    [
        ("taken", "secret-1", False, "exists already"),
        ("nobody", "secret-1", True, "no user"),
        ("bad name", "secret-1", False, "username"),
        ("fine", "short", False, "password"),
        ("fine", "x" * 73, False, "password"),
    ],
)
def test_refuses(db, username, password, reset, reason):
    make_user(db, username="taken")
    with pytest.raises(ValueError, match=reason):
        set_account(db, username, password, reset=reset, rounds=FAST_BCRYPT_ROUNDS)
    assert _user(db, "fine") is None
