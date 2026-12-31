"""F17 practice mode, F18 live status, and the read/edit endpoints behind the admin pages."""

from contextlib import nullcontext

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.db import get_session_factory
from app.services import live
from tests.factories import (
    attach,
    headers,
    make_contest,
    make_problem,
    make_submission,
    make_testcase,
    make_user,
)


@pytest.fixture
def admin(db: Session) -> dict[str, str]:
    return headers(make_user(db, role="admin"))


@pytest.fixture
def student(db: Session) -> dict[str, str]:
    return headers(make_user(db))


def make_practice(api: TestClient, admin: dict, problem_id: int, **fields) -> None:
    body = {"is_practice": True, **fields}
    assert (
        api.patch(f"/api/admin/problems/{problem_id}", json=body, headers=admin).status_code == 200
    )


# --- F17 ---


def test_practice_is_empty_before_any_practice_problem(api, student) -> None:
    body = api.get("/api/practice/problems", headers=student).json()
    assert body == {"items": [], "page": 1, "size": 20, "total": 0, "tags": []}


def test_practice_lists_only_practice_problems_with_filters(api, db, admin, student) -> None:
    arrays = make_problem(db, title="Sum", level="easy")
    graphs = make_problem(db, title="Paths", level="hard")
    make_problem(db, title="Exam only")
    make_practice(api, admin, arrays.id, tags=["Arrays ", "basics", "arrays"])
    make_practice(api, admin, graphs.id, tags=["graphs"])

    def titles(query: str) -> list[str]:
        response = api.get(f"/api/practice/problems{query}", headers=student)
        return [item["title"] for item in response.json()["items"]]

    everything = api.get("/api/practice/problems", headers=student).json()
    assert everything["total"] == 2
    assert everything["tags"] == ["arrays", "basics", "graphs"]
    assert titles("?tag=arrays") == ["Sum"]
    assert titles("?level=hard") == ["Paths"]
    assert titles("?search=pat") == ["Paths"]
    assert titles("?tag=graphs&level=easy") == []


def test_practice_problem_can_be_opened_and_submitted(api, db, admin, student) -> None:
    problem = make_problem(db)
    make_practice(api, admin, problem.id)
    item = api.get("/api/practice/problems", headers=student).json()["items"][0]
    url = f"/api/contests/{item['contest_id']}/problems/{item['id']}"
    assert api.get(url, headers=student).status_code == 200
    source = {"language": "python3", "source_code": "print(1)"}
    assert api.post(f"{url}/submit", json=source, headers=student).status_code == 201


def test_practice_contest_is_hidden_and_its_code_reserved(api, db, admin, student) -> None:
    make_practice(api, admin, make_problem(db).id)
    for who in (admin, student):
        assert api.get("/api/contests", headers=who).json()["total"] == 0
    response = api.post(
        "/api/admin/contests", json={"code": "practice", "title": "Mine"}, headers=admin
    )
    assert response.status_code == 409


def test_turning_practice_off_removes_the_problem(api, db, admin, student) -> None:
    problem = make_problem(db)
    make_practice(api, admin, problem.id)
    api.patch(f"/api/admin/problems/{problem.id}", json={"is_practice": False}, headers=admin)
    assert api.get("/api/practice/problems", headers=student).json()["total"] == 0


def test_create_problem_directly_as_practice(api, admin, student) -> None:
    body = {
        "code": "P_NEW",
        "title": "New",
        "statement_md": "x",
        "level": "easy",
        "is_practice": True,
    }
    assert api.post("/api/admin/problems", json=body, headers=admin).status_code == 201
    assert api.get("/api/practice/problems", headers=student).json()["total"] == 1
    assert api.post("/api/admin/problems", json=body, headers=admin).status_code == 409


def test_blank_tag_is_rejected(api, db, admin) -> None:
    url = f"/api/admin/problems/{make_problem(db).id}"
    assert api.patch(url, json={"tags": [" "]}, headers=admin).status_code == 400


# --- F18 ---


@pytest.fixture
def live_api(app: FastAPI, api: TestClient, db: Session) -> TestClient:
    app.dependency_overrides[get_session_factory] = lambda: lambda: nullcontext(db)
    return api


def test_events_send_final_status_and_end(live_api, db) -> None:
    user = make_user(db)
    submission = make_submission(db, user, make_contest(db), make_problem(db), status="AC")
    response = live_api.get(f"/api/submissions/{submission.id}/events", headers=headers(user))
    assert response.headers["content-type"].startswith("text/event-stream")
    assert response.text == (f'event: status\ndata: {{"id": {submission.id}, "status": "AC"}}\n\n')


def test_events_report_each_change_once(live_api, db, monkeypatch) -> None:
    statuses = iter(["PENDING", "PENDING", "JUDGING", "WA"])
    monkeypatch.setattr(live, "_read_status", lambda *_: next(statuses))
    monkeypatch.setattr(live, "CHECK_INTERVAL_SECONDS", 0)
    user = make_user(db)
    submission = make_submission(db, user, make_contest(db), make_problem(db))
    text = live_api.get(f"/api/submissions/{submission.id}/events", headers=headers(user)).text
    assert [s for s in ("PENDING", "JUDGING", "WA") if text.count(f'"{s}"') == 1] == [
        "PENDING",
        "JUDGING",
        "WA",
    ]


def test_events_of_someone_else_are_404(live_api, db, student) -> None:
    submission = make_submission(db, make_user(db), make_contest(db), make_problem(db))
    response = live_api.get(f"/api/submissions/{submission.id}/events", headers=student)
    assert response.status_code == 404


# --- admin pages ---


def test_admin_reads_are_admin_only(api, db, student) -> None:
    contest, problem = make_contest(db), make_problem(db)
    for path in (
        "problems",
        f"problems/{problem.id}",
        f"contests/{contest.id}",
        f"contests/{contest.id}/problems",
        f"contests/{contest.id}/submissions",
    ):
        assert api.get(f"/api/admin/{path}", headers=student).status_code == 403


def test_admin_problem_list_counts_and_search(api, db, admin) -> None:
    problem = make_problem(db, title="Needle")
    make_problem(db, title="Other")
    attach(db, make_contest(db), problem)
    make_testcase(db, problem, 1)
    make_testcase(db, problem, 2)
    body = api.get("/api/admin/problems?search=needle", headers=admin).json()
    assert body["total"] == 1
    assert (body["items"][0]["testcase_count"], body["items"][0]["contest_count"]) == (2, 1)


def test_admin_edits_and_detaches_contest_problem(api, db, admin) -> None:
    contest, problem = make_contest(db), make_problem(db)
    attach(db, contest, problem)
    url = f"/api/admin/contests/{contest.id}/problems"
    changed = api.patch(f"{url}/{problem.id}", json={"max_points": 50}, headers=admin)
    assert (changed.json()["max_points"], changed.json()["order_index"]) == (50, 1)
    assert api.get(url, headers=admin).json()[0]["max_points"] == 50
    assert api.delete(f"{url}/{problem.id}", headers=admin).status_code == 204
    assert api.get(url, headers=admin).json() == []
    assert api.delete(f"{url}/{problem.id}", headers=admin).status_code == 404


def test_admin_sees_everyones_submissions_with_filters(api, db, admin) -> None:
    contest, problem = make_contest(db), make_problem(db)
    alice, bob = make_user(db, username="alice"), make_user(db, username="bob")
    make_submission(db, alice, contest, problem, status="AC")
    make_submission(db, bob, contest, problem, status="WA")
    url = f"/api/admin/contests/{contest.id}/submissions"
    everyone = api.get(url, headers=admin).json()["items"]
    assert [item["username"] for item in everyone] == ["bob", "alice"]
    assert api.get(f"{url}?status=AC", headers=admin).json()["total"] == 1
    assert api.get(f"{url}?search=bo", headers=admin).json()["items"][0]["username"] == "bob"


def test_problem_position_ignores_search(api, db, student) -> None:
    contest = make_contest(db)
    attach(db, contest, make_problem(db, title="First"), order_index=1)
    second = make_problem(db, title="Second")
    attach(db, contest, second, order_index=2)
    url = f"/api/contests/{contest.id}/problems"
    assert api.get(f"{url}?search=second", headers=student).json()["items"][0]["position"] == 2
    assert api.get(f"{url}/{second.id}", headers=student).json()["position"] == 2
