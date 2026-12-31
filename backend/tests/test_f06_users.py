"""F6: CSV import, user list, participants, private contests, change password."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import ContestParticipant, User
from app.security import verify_password
from app.services import user_import
from app.services.user_import import MAX_IMPORT_ROWS, parse_user_csv
from tests.factories import (
    DEFAULT_PASSWORD,
    headers,
    make_contest,
    make_participant,
    make_user,
)

HEADER = "username,full_name,password\n"


@pytest.fixture(autouse=True)
def fast_hashing(monkeypatch: pytest.MonkeyPatch) -> None:
    original = user_import.import_users

    def fast(db, data, contest_id, rounds=4):
        return original(db, data, contest_id, rounds)

    monkeypatch.setattr(user_import, "import_users", fast)


@pytest.fixture
def admin(db: Session) -> User:
    return make_user(db, role="admin")


def _import(api: TestClient, admin: User, text: str, **form) -> dict:
    response = api.post(
        "/api/admin/users/import",
        files={"file": ("class.csv", text.encode("utf-8"), "text/csv")},
        data=form,
        headers=headers(admin),
    )
    return response


# --- CSV parsing (no DB) ---


def test_parse_reports_every_bad_line() -> None:
    text = (
        "﻿Username,Full_Name,Password\r\n"
        "imp_ok,Nguyễn Văn A,secret1\r\n"
        ",Nobody,secret1\r\n"
        "\r\n"
        "bad name,X,secret1\r\n"
        "imp_short,Y,123\r\n"
        "imp_ok,Again,secret1\r\n"
        "imp_fields,Z\r\n"
        "imp_blank,   ,secret1\r\n"
    )

    rows, errors = parse_user_csv(text.encode("utf-8"))

    assert [row.username for row in rows] == ["imp_ok"]
    assert [(e.line, e.reason.split(" ")[0]) for e in errors] == [
        (3, "username"),
        (5, "username"),
        (6, "password"),
        (7, "username"),
        (8, "expected"),
        (9, "full_name"),
    ]


@pytest.mark.parametrize(
    ("data", "message"),
    [
        (b"\xff\xfe", "UTF-8"),
        (b"user,name\nx,y\n", "first line"),
        (b"", "first line"),
        (HEADER.encode(), "no rows"),
        ((HEADER + "u,n,secret1\n" * (MAX_IMPORT_ROWS + 1)).encode(), "Too many rows"),
    ],
)
def test_parse_file_level_errors(data: bytes, message: str) -> None:
    with pytest.raises(Exception) as excinfo:
        parse_user_csv(data)

    assert message in excinfo.value.message


# --- POST /api/admin/users/import ---


def test_import_creates_users_and_adds_participants(
    api: TestClient, db: Session, admin: User
) -> None:
    contest = make_contest(db, is_public=False)
    existing = make_user(db, username="imp_existing", full_name="Old Name")
    text = (
        HEADER
        + "imp_new1,Nguyễn Văn A,pass111\nimp_new2,Tran B,pass222\nimp_existing,New,x123456\n"
    )

    response = _import(api, admin, text, contest_id=str(contest.id))

    assert response.status_code == 200
    assert response.json() == {
        "created": 2,
        "existing": 1,
        "added_to_contest": 3,
        "errors": [],
    }
    new1 = db.scalar(select(User).where(User.username == "imp_new1"))
    assert new1.full_name == "Nguyễn Văn A"
    assert new1.role == "student"
    assert verify_password("pass111", new1.password_hash)
    db.refresh(existing)
    assert existing.full_name == "Old Name"  # existing users are not changed
    members = db.scalars(
        select(ContestParticipant.user_id).where(ContestParticipant.contest_id == contest.id)
    ).all()
    assert len(members) == 3


def test_import_with_a_bad_row_saves_nothing(api: TestClient, db: Session, admin: User) -> None:
    response = _import(api, admin, HEADER + "imp_fine,A,secret1\nimp_bad,B,1\n")

    assert response.status_code == 200
    body = response.json()
    assert (body["created"], body["errors"][0]["line"]) == (0, 3)
    assert db.scalar(select(User).where(User.username == "imp_fine")) is None


def test_import_unknown_contest_is_404(api: TestClient, admin: User) -> None:
    response = _import(api, admin, HEADER + "imp_x,A,secret1\n", contest_id="999999")

    assert response.status_code == 404


def test_import_too_large_is_413(api: TestClient, admin: User) -> None:
    big = HEADER + "x" * (user_import.MAX_IMPORT_BYTES + 1)

    response = _import(api, admin, big)

    assert response.status_code == 413
    assert response.json()["error"]["code"] == "FILE_TOO_LARGE"


# --- users list ---


def test_list_users_search_and_shape(api: TestClient, db: Session, admin: User) -> None:
    make_user(db, username="lst_findme", full_name="Le Van C")
    make_user(db, username="lst_other", full_name="Someone")

    body = api.get("/api/admin/users?search=VAN%20c", headers=headers(admin)).json()

    assert body["total"] == 1
    item = body["items"][0]
    assert item["username"] == "lst_findme"
    assert set(item) == {"id", "username", "full_name", "role", "email", "created_at"}


def test_students_cannot_list_users(api: TestClient, db: Session) -> None:
    assert api.get("/api/admin/users", headers=headers(make_user(db))).status_code == 403


# --- participants and private contests ---


def test_participants_add_list_remove(api: TestClient, db: Session, admin: User) -> None:
    contest = make_contest(db, is_public=False)
    one, two = make_user(db, username="par_1"), make_user(db, username="par_2")
    url = f"/api/admin/contests/{contest.id}/participants"

    added = api.post(url, json={"user_ids": [one.id, two.id, one.id]}, headers=headers(admin))
    again = api.post(url, json={"user_ids": [one.id]}, headers=headers(admin))
    listed = api.get(url, headers=headers(admin)).json()
    removed = api.delete(f"{url}/{one.id}", headers=headers(admin))
    removed_again = api.delete(f"{url}/{one.id}", headers=headers(admin))

    assert added.json() == {"added": 2}
    assert again.json() == {"added": 0}
    assert [u["username"] for u in listed["items"]] == ["par_1", "par_2"]
    assert removed.status_code == 204
    assert removed_again.status_code == 404


def test_add_unknown_user_is_404(api: TestClient, db: Session, admin: User) -> None:
    contest = make_contest(db)

    response = api.post(
        f"/api/admin/contests/{contest.id}/participants",
        json={"user_ids": [999999]},
        headers=headers(admin),
    )

    assert response.status_code == 404
    assert "999999" in response.json()["error"]["message"]


def test_participant_lists_on_unknown_contest_are_404(api: TestClient, admin: User) -> None:
    url = "/api/admin/contests/999999/participants"

    assert api.get(url, headers=headers(admin)).status_code == 404
    assert api.post(url, json={"user_ids": [1]}, headers=headers(admin)).status_code == 404
    assert api.delete(f"{url}/1", headers=headers(admin)).status_code == 404


def test_private_contest_visible_to_participants_only(api: TestClient, db: Session) -> None:
    contest = make_contest(db, is_public=False)
    insider, outsider = make_user(db), make_user(db)
    make_participant(db, contest, insider)

    def ids(user: User) -> list[int]:
        body = api.get("/api/contests?size=100", headers=headers(user)).json()
        return [item["id"] for item in body["items"]]

    assert contest.id in ids(insider)
    assert contest.id not in ids(outsider)
    assert api.get(f"/api/contests/{contest.id}", headers=headers(insider)).status_code == 200
    assert api.get(f"/api/contests/{contest.id}", headers=headers(outsider)).status_code == 404


# --- change password ---


def test_change_password(api: TestClient, db: Session) -> None:
    user = make_user(db)

    response = api.post(
        "/api/auth/change-password",
        json={"old_password": DEFAULT_PASSWORD, "new_password": "brand-new"},
        headers=headers(user),
    )

    assert response.status_code == 204
    db.refresh(user)
    assert verify_password("brand-new", user.password_hash)


@pytest.mark.parametrize(
    ("body", "fragment"),
    [
        ({"old_password": "wrong-one", "new_password": "brand-new"}, "old_password"),
        ({"old_password": DEFAULT_PASSWORD, "new_password": "12345"}, "new_password"),
        ({"old_password": DEFAULT_PASSWORD, "new_password": "é" * 40}, "new_password"),
    ],
)
def test_change_password_errors_are_400(
    api: TestClient, db: Session, body: dict, fragment: str
) -> None:
    response = api.post("/api/auth/change-password", json=body, headers=headers(make_user(db)))

    assert response.status_code == 400
    assert fragment in response.json()["error"]["message"]


def test_parse_keeps_password_spaces() -> None:
    rows, errors = parse_user_csv((HEADER + " imp_sp , Name ,  pass  \n").encode())

    assert errors == []
    assert (rows[0].username, rows[0].full_name, rows[0].password) == ("imp_sp", "Name", "  pass  ")
