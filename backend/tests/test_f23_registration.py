import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.emails import is_valid_email, mailbox_key
from app.errors import AppError
from app.models import User
from app.schemas.auth import RegisterRequest
from app.services import registration
from tests.conftest import TEST_JWT_SECRET
from tests.factories import auth_header, make_contest, make_user

URL = "/api/auth/register"


def form(**changes: str) -> dict[str, str]:
    return {
        "username": "new.student",
        "full_name": "Nguyễn Văn Á",
        "email": "New.Student@school.edu.vn",
        "password": "secret123",
    } | changes


def test_register_creates_a_signed_in_student(api: TestClient, db: Session) -> None:
    response = api.post(URL, json=form(full_name="  Nguyễn Văn Á "))

    assert response.status_code == 201
    body = response.json()
    assert body["user"]["role"] == "student"
    assert body["user"]["full_name"] == "Nguyễn Văn Á"
    assert "email" not in body["user"]
    me = api.get("/api/auth/me", headers={"Authorization": f"Bearer {body['token']}"})
    assert me.json() == body["user"]
    user = db.scalar(select(User).where(User.username == "new.student"))
    assert user.email == "New.Student@school.edu.vn"
    assert user.password_hash != "secret123"
    login = api.post("/api/auth/login", json={"username": "new.student", "password": "secret123"})
    assert login.status_code == 200


def test_role_in_the_request_is_ignored(api: TestClient) -> None:
    assert api.post(URL, json=form(role="admin")).json()["user"]["role"] == "student"


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("an@school.edu.vn", "an@school.edu.vn"),
        ("an@school.edu.vn", "AN@School.edu.vn"),
        ("an@school.edu.vn", "an+2@school.edu.vn"),
        ("an.nguyen@gmail.com", "annguyen+bot@googlemail.com"),
    ],
)
def test_one_mailbox_has_one_account(api: TestClient, first: str, second: str) -> None:
    assert api.post(URL, json=form(email=first)).status_code == 201

    response = api.post(URL, json=form(username="other", email=second))

    assert response.status_code == 409
    assert response.json()["error"]["code"] == "EMAIL_TAKEN"


def test_username_is_unique_whatever_the_case(api: TestClient, db: Session) -> None:
    make_user(db, username="Teacher")

    response = api.post(URL, json=form(username="teacher"))

    assert response.status_code == 409
    assert response.json()["error"]["code"] == "USERNAME_TAKEN"


@pytest.mark.parametrize(
    "changes",
    [
        {"username": "ab"},
        {"username": "has space"},
        {"username": "name\u202e"},
        {"full_name": "   "},
        {"full_name": "A\u202eB"},
        {"full_name": "A\x00B"},
        {"full_name": "x" * 201},
        {"password": "12345"},
        {"password": "p" * 73},
        {"email": "e" * 300 + "@school.edu.vn"},
    ],
)
def test_bad_fields_are_refused(api: TestClient, changes: dict[str, str]) -> None:
    response = api.post(URL, json=form(**changes))

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_bad_email_has_its_own_code(api: TestClient) -> None:
    response = api.post(URL, json=form(email="not-an-email"))

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "EMAIL_INVALID"


@pytest.mark.parametrize("email", ["a@b.vn", "a.b+c@mail.school.edu.vn", "o'neil@x-y.org"])
def test_valid_emails(email: str) -> None:
    assert is_valid_email(email)


@pytest.mark.parametrize(
    "email",
    ["", "a", "a@b", "@b.vn", "a@", "a b@c.vn", "a@@b.vn", ".a@b.vn", "a.@b.vn", "a..b@c.vn"]
    + ["a@-b.vn", "a@b-.vn", "a@b..vn", "a@1.2.3.4", "a@b.vn\n", "x" * 65 + "@b.vn"],
)
def test_invalid_emails(email: str) -> None:
    assert not is_valid_email(email)


def test_dots_matter_outside_gmail() -> None:
    assert mailbox_key("a.b@school.edu.vn") != mailbox_key("ab@school.edu.vn")


@pytest.mark.parametrize(
    ("constraint", "code"),
    [("uq_users_email_key", "EMAIL_TAKEN"), ("uq_users_username", "USERNAME_TAKEN")],
)
def test_losing_a_race_names_the_field(
    db: Session, monkeypatch: pytest.MonkeyPatch, constraint: str, code: str
) -> None:
    """Both requests passed the checks; the database refuses the second one."""

    class Refused(Exception):
        class diag:  # noqa: N801 (psycopg's name)
            constraint_name = constraint

    def commit() -> None:
        raise IntegrityError("insert", {}, Refused())

    monkeypatch.setattr(db, "commit", commit)
    with pytest.raises(AppError) as caught:
        registration.register(db, RegisterRequest(**form()), rounds=4)
    assert caught.value.code == code


def test_accounts_without_email_can_coexist_and_admin_sees_emails(
    api: TestClient, db: Session
) -> None:
    make_user(db)
    make_user(db)
    admin = make_user(db, role="admin")
    api.post(URL, json=form())

    found = api.get(
        "/api/admin/users?search=school.edu", headers=auth_header(admin, TEST_JWT_SECRET)
    ).json()

    assert [item["email"] for item in found["items"]] == ["New.Student@school.edu.vn"]


def test_import_does_not_add_someone_who_took_a_students_username(
    api: TestClient, db: Session
) -> None:
    contest = make_contest(db, is_public=False)
    admin = make_user(db, role="admin")
    api.post(URL, json=form(username="20261234"))
    csv = "username,full_name,password\nfine,Fine,secret-1\n20261234,Real Student,secret-1\n"

    response = api.post(
        "/api/admin/users/import",
        files={"file": ("class.csv", csv)},
        data={"contest_id": contest.id},
        headers=auth_header(admin, TEST_JWT_SECRET),
    )

    body = response.json()
    assert (body["created"], body["existing"], body["added_to_contest"]) == (0, 0, 0)
    assert [error["line"] for error in body["errors"]] == [3]
    assert "New.Student@school.edu.vn" in body["errors"][0]["reason"]
