"""PATCH contest/problem (F1 show_leaderboard, F9 checker fields) and checker upload (F9)."""

from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.config import Settings
from app.models import User
from tests.factories import headers, make_contest, make_problem, make_user


@pytest.fixture
def admin(db: Session) -> User:
    return make_user(db, role="admin")


def test_patch_contest_changes_only_sent_fields(api: TestClient, db: Session, admin: User) -> None:
    contest = make_contest(db, title="Old", description="Keep me")

    response = api.patch(
        f"/api/admin/contests/{contest.id}",
        json={"title": "New", "show_leaderboard": False, "end_time": "2027-01-01T00:00:00"},
        headers=headers(admin),
    )

    assert response.status_code == 200
    body = response.json()
    assert (body["title"], body["description"], body["show_leaderboard"]) == (
        "New",
        "Keep me",
        False,
    )
    assert body["end_time"] == "2027-01-01T00:00:00Z"


def test_patch_contest_can_clear_times_but_not_title(
    api: TestClient, db: Session, admin: User
) -> None:
    contest = make_contest(db)
    url = f"/api/admin/contests/{contest.id}"

    cleared = api.patch(url, json={"start_time": None}, headers=headers(admin))
    null_title = api.patch(url, json={"title": None}, headers=headers(admin))

    assert cleared.status_code == 200
    assert null_title.status_code == 400


def test_patch_contest_checks_end_after_start_with_stored_values(
    api: TestClient, db: Session, admin: User
) -> None:
    contest = make_contest(db)
    url = f"/api/admin/contests/{contest.id}"
    api.patch(url, json={"start_time": "2026-12-10T00:00:00Z"}, headers=headers(admin))

    response = api.patch(url, json={"end_time": "2026-12-01T00:00:00Z"}, headers=headers(admin))

    assert response.status_code == 400
    assert "end_time" in response.json()["error"]["message"]


def test_patch_problem_checker_fields(api: TestClient, db: Session, admin: User) -> None:
    problem = make_problem(db)

    response = api.patch(
        f"/api/admin/problems/{problem.id}",
        json={"checker_type": "float", "float_epsilon": 1e-4, "time_limit_ms": 2000},
        headers=headers(admin),
    )

    assert response.status_code == 200
    body = response.json()
    assert (body["checker_type"], body["float_epsilon"], body["time_limit_ms"]) == (
        "float",
        1e-4,
        2000,
    )


@pytest.mark.parametrize(
    "body",
    [{"checker_type": "fuzzy"}, {"float_epsilon": 0}, {"float_epsilon": 2}, {"level": None}],
)
def test_patch_problem_rejects_bad_values(
    api: TestClient, db: Session, admin: User, body: dict
) -> None:
    problem = make_problem(db)

    assert (
        api.patch(
            f"/api/admin/problems/{problem.id}", json=body, headers=headers(admin)
        ).status_code
        == 400
    )


def test_patch_unknown_is_404_and_students_get_403(api: TestClient, db: Session) -> None:
    admin, student = make_user(db, role="admin"), make_user(db)

    assert (
        api.patch("/api/admin/problems/999999", json={}, headers=headers(admin)).status_code == 404
    )
    assert (
        api.patch("/api/admin/contests/999999", json={}, headers=headers(admin)).status_code == 404
    )
    assert api.patch("/api/admin/contests/1", json={}, headers=headers(student)).status_code == 403


def test_create_problem_with_checker_fields(api: TestClient, admin: User) -> None:
    response = api.post(
        "/api/admin/problems",
        json={
            "code": "P_F9_FLOAT",
            "title": "Float",
            "statement_md": "x",
            "level": "easy",
            "checker_type": "float",
            "float_epsilon": 0.001,
        },
        headers=headers(admin),
    )

    assert response.status_code == 201
    assert response.json()["checker_type"] == "float"


# --- checker upload ---


def _upload(api: TestClient, admin: User, problem_id: int, data: bytes):
    return api.post(
        f"/api/admin/problems/{problem_id}/checker",
        files={"file": ("checker.cpp", data, "text/plain")},
        headers=headers(admin),
    )


def test_checker_upload_saves_file_with_lf(
    api: TestClient, db: Session, admin: User, settings: Settings
) -> None:
    problem = make_problem(db)

    first = _upload(api, admin, problem.id, b"int main() {}\r\n")
    second = _upload(api, admin, problem.id, b"// v2\n")

    assert first.status_code == 201
    assert first.json() == {"size_bytes": 15}
    assert second.status_code == 201
    folder = Path(settings.problems_dir) / str(problem.id)
    assert (folder / "checker.cpp").read_bytes() == b"// v2\n"
    assert [p.name for p in folder.iterdir()] == ["checker.cpp"]  # no temp files left


@pytest.mark.parametrize(
    ("data", "status"), [(b"   ", 400), (b"\xff\xfe", 400), (b"x" * (256 * 1024 + 1), 413)]
)
def test_checker_upload_rejects_bad_files(
    api: TestClient, db: Session, admin: User, data: bytes, status: int
) -> None:
    assert _upload(api, admin, make_problem(db).id, data).status_code == status


def test_checker_upload_unknown_problem_is_404(api: TestClient, admin: User) -> None:
    assert _upload(api, admin, 999999, b"int main(){}").status_code == 404


def test_checker_storage_error_is_503(
    api: TestClient, db: Session, admin: User, monkeypatch: pytest.MonkeyPatch
) -> None:
    def broken(*_args) -> None:
        raise OSError("disk full")

    monkeypatch.setattr("app.services.admin_edit.write_checker", broken)

    response = _upload(api, admin, make_problem(db).id, b"int main(){}")

    assert response.status_code == 503
    assert response.json()["error"]["code"] == "STORAGE_ERROR"


def test_custom_checker_needs_the_file_first(api: TestClient, db: Session, admin: User) -> None:
    problem = make_problem(db)
    url = f"/api/admin/problems/{problem.id}"

    before = api.patch(url, json={"checker_type": "custom"}, headers=headers(admin))
    _upload(api, admin, problem.id, b"int main() {}")
    after = api.patch(url, json={"checker_type": "custom"}, headers=headers(admin))

    assert before.status_code == 400
    assert after.status_code == 200
    assert after.json()["checker_type"] == "custom"


def test_create_problem_cannot_start_as_custom(api: TestClient, admin: User) -> None:
    body = {"code": "P_F9_C", "title": "C", "statement_md": "x", "level": "easy"}

    response = api.post(
        "/api/admin/problems", json={**body, "checker_type": "custom"}, headers=headers(admin)
    )

    assert response.status_code == 400
