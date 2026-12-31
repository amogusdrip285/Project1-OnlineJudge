"""Admin endpoints: contests, problems, attaching problems (MASTER_PLAN §6.2)."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.errors import AppError
from app.models import Contest, ContestProblem, Problem, User
from app.services.admin import _commit_or_conflict
from tests.conftest import TEST_JWT_SECRET
from tests.factories import attach, auth_header, make_contest, make_problem, make_user

CONTEST_BODY = {
    "code": "w3contest",
    "title": "Week 3 contest",
    "description": "Practice",
    "start_time": "2026-12-01T00:00:00Z",
    "end_time": "2026-12-31T00:00:00Z",
    "is_public": True,
}
PROBLEM_BODY = {
    "code": "P_W3_SUM",
    "title": "Sum of N numbers",
    "statement_md": "Read N then N numbers; print the sum.",
    "level": "easy",
    "time_limit_ms": 2000,
    "memory_limit_mb": 128,
}
ADMIN_ROUTES = [
    ("/api/admin/contests", CONTEST_BODY),
    ("/api/admin/problems", PROBLEM_BODY),
    ("/api/admin/contests/1/problems", {"problem_id": 1, "max_points": 100, "order_index": 1}),
]


@pytest.fixture
def admin(db: Session) -> User:
    return make_user(db, role="admin")


@pytest.fixture
def admin_headers(admin: User) -> dict[str, str]:
    return auth_header(admin, TEST_JWT_SECRET)


@pytest.fixture
def student_headers(db: Session) -> dict[str, str]:
    return auth_header(make_user(db), TEST_JWT_SECRET)


# --- access control ---


@pytest.mark.parametrize(("path", "body"), ADMIN_ROUTES)
def test_admin_routes_need_a_token(api: TestClient, path: str, body: dict) -> None:
    response = api.post(path, json=body)

    assert response.status_code == 401
    assert response.json()["error"]["code"] == "UNAUTHORIZED"


@pytest.mark.parametrize(("path", "body"), ADMIN_ROUTES)
def test_students_get_403_on_admin_routes(
    api: TestClient, student_headers: dict[str, str], path: str, body: dict
) -> None:
    response = api.post(path, json=body, headers=student_headers)

    assert response.status_code == 403
    assert response.json()["error"]["code"] == "FORBIDDEN"


# --- POST /api/admin/contests ---


def test_create_contest_returns_201_and_contest(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    response = api.post("/api/admin/contests", json=CONTEST_BODY, headers=admin_headers)

    assert response.status_code == 201
    body = response.json()
    assert body == {"id": body["id"], **CONTEST_BODY, "show_leaderboard": True}
    assert db.get(Contest, body["id"]).code == "w3contest"


def test_create_contest_defaults_and_naive_times_are_utc(
    api: TestClient, admin_headers: dict[str, str]
) -> None:
    payload = {"code": "minimal", "title": "Minimal", "start_time": "2026-12-01T07:00:00"}

    response = api.post("/api/admin/contests", json=payload, headers=admin_headers)

    assert response.status_code == 201
    body = response.json()
    assert body["description"] == ""
    assert body["is_public"] is True
    assert body["start_time"] == "2026-12-01T07:00:00Z"
    assert body["end_time"] is None


def test_create_contest_duplicate_code_is_409(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    make_contest(db, code="w3contest")

    response = api.post("/api/admin/contests", json=CONTEST_BODY, headers=admin_headers)

    assert response.status_code == 409
    assert response.json()["error"]["code"] == "CONFLICT"


@pytest.mark.parametrize(
    ("override", "field"),
    [
        ({"code": "has space"}, "code"),
        ({"code": ""}, "code"),
        ({"code": "x" * 51}, "code"),
        ({"title": "   "}, "title"),
        ({"title": "bad\x00title"}, "title"),
        ({"end_time": "2026-11-01T00:00:00Z"}, "end_time"),
        ({"start_time": "not a date"}, "start_time"),
    ],
)
def test_create_contest_rejects_bad_input(
    api: TestClient, admin_headers: dict[str, str], override: dict, field: str
) -> None:
    response = api.post(
        "/api/admin/contests", json={**CONTEST_BODY, **override}, headers=admin_headers
    )

    assert response.status_code == 400
    error = response.json()["error"]
    assert error["code"] == "VALIDATION_ERROR"
    assert field in error["message"]


# --- POST /api/admin/problems ---


def test_create_problem_returns_201_and_problem(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    response = api.post("/api/admin/problems", json=PROBLEM_BODY, headers=admin_headers)

    assert response.status_code == 201
    body = response.json()
    assert body == {
        "id": body["id"],
        **PROBLEM_BODY,
        "checker_type": "exact",
        "float_epsilon": 1e-6,
        "tags": [],
        "title_vi": "",
        "statement_vi_md": "",
        "is_practice": False,
    }
    assert db.get(Problem, body["id"]).title == "Sum of N numbers"


def test_create_problem_uses_default_limits(api: TestClient, admin_headers: dict[str, str]) -> None:
    payload = {k: PROBLEM_BODY[k] for k in ("code", "title", "statement_md", "level")}

    response = api.post("/api/admin/problems", json=payload, headers=admin_headers)

    assert response.status_code == 201
    assert response.json()["time_limit_ms"] == 1000
    assert response.json()["memory_limit_mb"] == 256


def test_create_problem_duplicate_code_is_409(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    make_problem(db, code="P_W3_SUM")

    response = api.post("/api/admin/problems", json=PROBLEM_BODY, headers=admin_headers)

    assert response.status_code == 409
    assert response.json()["error"]["code"] == "CONFLICT"


@pytest.mark.parametrize(
    ("override", "field"),
    [
        ({"level": "insane"}, "level"),
        ({"time_limit_ms": 50}, "time_limit_ms"),
        ({"time_limit_ms": 60_000}, "time_limit_ms"),
        ({"memory_limit_mb": 4096}, "memory_limit_mb"),
        ({"statement_md": "a\x00b"}, "statement_md"),
    ],
)
def test_create_problem_rejects_bad_input(
    api: TestClient, admin_headers: dict[str, str], override: dict, field: str
) -> None:
    response = api.post(
        "/api/admin/problems", json={**PROBLEM_BODY, **override}, headers=admin_headers
    )

    assert response.status_code == 400
    assert field in response.json()["error"]["message"]


# --- POST /api/admin/contests/{id}/problems ---


def test_attach_problem_returns_201_and_student_sees_it(
    api: TestClient, db: Session, admin_headers: dict[str, str], student_headers: dict[str, str]
) -> None:
    contest = make_contest(db)
    problem = make_problem(db)
    payload = {"problem_id": problem.id, "max_points": 150, "order_index": 2}

    response = api.post(
        f"/api/admin/contests/{contest.id}/problems", json=payload, headers=admin_headers
    )

    assert response.status_code == 201
    assert response.json() == {"contest_id": contest.id, **payload}
    listing = api.get(f"/api/contests/{contest.id}/problems", headers=student_headers).json()
    assert [item["id"] for item in listing["items"]] == [problem.id]
    assert listing["total_max_points"] == 150


def test_attach_problem_twice_is_409(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    contest, problem = make_contest(db), make_problem(db)
    attach(db, contest, problem)

    response = api.post(
        f"/api/admin/contests/{contest.id}/problems",
        json={"problem_id": problem.id, "max_points": 100, "order_index": 1},
        headers=admin_headers,
    )

    assert response.status_code == 409


def test_attach_problem_unknown_contest_or_problem_is_404(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    contest, problem = make_contest(db), make_problem(db)
    body = {"max_points": 100, "order_index": 1}

    no_contest = api.post(
        "/api/admin/contests/999999999/problems",
        json={**body, "problem_id": problem.id},
        headers=admin_headers,
    )
    no_problem = api.post(
        f"/api/admin/contests/{contest.id}/problems",
        json={**body, "problem_id": 999999999},
        headers=admin_headers,
    )

    assert no_contest.status_code == 404
    assert no_contest.json()["error"]["message"] == "Contest not found"
    assert no_problem.status_code == 404
    assert no_problem.json()["error"]["message"] == "Problem not found"


@pytest.mark.parametrize("override", [{"max_points": 0}, {"order_index": -1}, {"problem_id": 0}])
def test_attach_problem_rejects_bad_numbers(
    api: TestClient, db: Session, admin_headers: dict[str, str], override: dict
) -> None:
    contest, problem = make_contest(db), make_problem(db)
    payload = {"problem_id": problem.id, "max_points": 100, "order_index": 1, **override}

    response = api.post(
        f"/api/admin/contests/{contest.id}/problems", json=payload, headers=admin_headers
    )

    assert response.status_code == 400
    assert db.scalar(select(ContestProblem).where(ContestProblem.contest_id == contest.id)) is None


def test_commit_conflict_from_a_race_becomes_409(db: Session) -> None:
    make_contest(db, code="raced")
    db.add(Contest(code="raced", title="Second writer"))

    with pytest.raises(AppError) as caught:
        _commit_or_conflict(db, "Contest code 'raced' already exists")

    assert caught.value.status_code == 409


def test_commit_non_unique_violation_is_not_reported_as_duplicate(db: Session) -> None:
    contest = make_contest(db)
    db.add(
        ContestProblem(contest_id=contest.id, problem_id=999_999_999, max_points=1, order_index=1)
    )

    with pytest.raises(IntegrityError):
        _commit_or_conflict(db, "Problem is already in this contest")
