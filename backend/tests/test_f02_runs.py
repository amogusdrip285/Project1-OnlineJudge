"""F2: run with custom input. Inserts PENDING test runs; owner or admin can read them."""

from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.config import Settings
from app.models import Contest, Problem, TestRun, User
from app.services.runs import delete_old_runs
from tests.factories import attach, headers, make_contest, make_problem, make_user

BODY = {"language": "python3", "source_code": "print(input())", "input": "3 5\n"}


@pytest.fixture
def target(db: Session) -> tuple[Contest, Problem]:
    contest, problem = make_contest(db), make_problem(db)
    attach(db, contest, problem)
    return contest, problem


def _run(api: TestClient, user: User, target, **changes):
    contest, problem = target
    return api.post(
        f"/api/contests/{contest.id}/problems/{problem.id}/run",
        json={**BODY, **changes},
        headers=headers(user),
    )


def test_run_creates_pending_row(api: TestClient, db: Session, target) -> None:
    student = make_user(db)

    response = _run(api, student, target)

    assert response.status_code == 201
    body = response.json()
    assert body["status"] == "PENDING"
    run = db.get(TestRun, body["run_id"])
    assert (run.user_id, run.problem_id, run.input, run.status) == (
        student.id,
        target[1].id,
        "3 5\n",
        "PENDING",
    )


def test_second_run_within_cooldown_is_429(api: TestClient, db: Session, target) -> None:
    student = make_user(db)

    assert _run(api, student, target).status_code == 201
    second = _run(api, student, target)

    assert second.status_code == 429
    assert "running" in second.json()["error"]["message"]


def test_runs_do_not_count_against_the_submit_cooldown(
    api: TestClient, db: Session, target
) -> None:
    student = make_user(db)
    contest, problem = target
    _run(api, student, target)

    submit = api.post(
        f"/api/contests/{contest.id}/problems/{problem.id}/submit",
        json={"language": "python3", "source_code": "print(1)"},
        headers=headers(student),
    )

    assert submit.status_code == 201


def test_input_too_large_is_413(api: TestClient, db: Session, target, settings: Settings) -> None:
    response = _run(api, make_user(db), target, input="x" * (settings.run_max_input_bytes + 1))

    assert response.status_code == 413
    assert response.json()["error"]["code"] == "INPUT_TOO_LARGE"


@pytest.mark.parametrize(
    "changes", [{"language": "rust"}, {"source_code": "   "}, {"input": "a\x00b"}]
)
def test_bad_run_requests_are_400(api: TestClient, db: Session, target, changes) -> None:
    assert _run(api, make_user(db), target, **changes).status_code == 400


def test_get_run_owner_admin_and_others(api: TestClient, db: Session, target) -> None:
    owner, other, admin = make_user(db), make_user(db), make_user(db, role="admin")
    run_id = _run(api, owner, target).json()["run_id"]
    db.execute(
        update(TestRun)
        .where(TestRun.id == run_id)
        .values(status="DONE", verdict="OK", stdout="3 5\n", stderr="", time_ms=4, memory_kb=10)
    )

    mine = api.get(f"/api/runs/{run_id}", headers=headers(owner))
    theirs = api.get(f"/api/runs/{run_id}", headers=headers(other))
    admins = api.get(f"/api/runs/{run_id}", headers=headers(admin))

    assert mine.status_code == 200
    body = mine.json()
    assert body.pop("created_at").endswith("Z")
    assert body == {
        "id": run_id,
        "status": "DONE",
        "verdict": "OK",
        "stdout": "3 5\n",
        "stderr": "",
        "compile_output": None,
        "time_ms": 4,
        "memory_kb": 10,
    }
    assert theirs.status_code == 404
    assert admins.status_code == 200


def test_delete_old_runs(db: Session, target) -> None:
    user = make_user(db)
    old = TestRun(
        user_id=user.id,
        problem_id=target[1].id,
        language="cpp17",
        source_code="x",
        input="",
        created_at=datetime.now(UTC) - timedelta(hours=25),
    )
    fresh = TestRun(
        user_id=user.id, problem_id=target[1].id, language="cpp17", source_code="x", input=""
    )
    db.add_all([old, fresh])
    db.flush()

    deleted = delete_old_runs(db)

    assert deleted >= 1
    remaining = db.scalars(select(TestRun.id).where(TestRun.user_id == user.id)).all()
    assert remaining == [fresh.id]
