"""F7 rejudge: reset final submissions to PENDING in one transaction; skip in-progress ones."""

from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Contest, Problem, Submission, SubmissionResult, User
from tests.factories import (
    attach,
    headers,
    make_contest,
    make_problem,
    make_result,
    make_submission,
    make_testcase,
    make_user,
)

JUDGED = {
    "tests_passed": 1,
    "tests_total": 2,
    "time_ms": 12,
    "memory_kb": 3000,
    "compile_output": "warning",
    "judging_started_at": datetime(2026, 11, 20, tzinfo=UTC),
    "judged_at": datetime(2026, 11, 20, tzinfo=UTC),
}


@pytest.fixture
def admin(db: Session) -> User:
    return make_user(db, role="admin")


@pytest.fixture
def setup(db: Session) -> tuple[Contest, Problem]:
    contest, problem = make_contest(db), make_problem(db)
    attach(db, contest, problem)
    return contest, problem


def _judged(db: Session, contest: Contest, problem: Problem, status: str = "PARTIAL"):
    sub = make_submission(db, make_user(db), contest, problem, status=status, score=50, **JUDGED)
    make_result(db, sub, make_testcase(db, problem, sub.id % 100000 + 1))
    return sub


def _assert_reset(db: Session, sub: Submission) -> None:
    db.refresh(sub)
    assert (sub.status, sub.score, sub.tests_passed, sub.tests_total) == ("PENDING", 0, 0, 0)
    assert sub.time_ms is sub.memory_kb is sub.compile_output is None
    assert sub.judging_started_at is sub.judged_at is None
    results = db.scalar(select(func.count()).where(SubmissionResult.submission_id == sub.id))
    assert results == 0


def test_rejudge_one_submission(api: TestClient, db: Session, admin: User, setup) -> None:
    sub = _judged(db, *setup)

    response = api.post(f"/api/admin/submissions/{sub.id}/rejudge", headers=headers(admin))

    assert response.status_code == 202
    assert response.json() == {"count": 1}
    _assert_reset(db, sub)


def test_rejudge_skips_in_progress_submission(
    api: TestClient, db: Session, admin: User, setup
) -> None:
    contest, problem = setup
    judging = make_submission(db, make_user(db), contest, problem, status="JUDGING")

    response = api.post(f"/api/admin/submissions/{judging.id}/rejudge", headers=headers(admin))

    assert response.json() == {"count": 0}
    db.refresh(judging)
    assert judging.status == "JUDGING"


def test_rejudge_all_of_a_problem(api: TestClient, db: Session, admin: User, setup) -> None:
    contest, problem = setup
    done = [_judged(db, contest, problem, status) for status in ("AC", "WA", "CE")]
    pending = make_submission(db, make_user(db), contest, problem)
    other_problem = make_problem(db)
    attach(db, contest, other_problem, order_index=2)
    untouched = _judged(db, contest, other_problem)

    response = api.post(
        f"/api/admin/contests/{contest.id}/problems/{problem.id}/rejudge", headers=headers(admin)
    )

    assert response.status_code == 202
    assert response.json() == {"count": 3}
    for sub in done:
        _assert_reset(db, sub)
    db.refresh(untouched)
    db.refresh(pending)
    assert untouched.status == "PARTIAL"
    assert pending.status == "PENDING"


def test_rejudge_not_found(api: TestClient, db: Session, admin: User, setup) -> None:
    contest, _ = setup
    loose = make_problem(db)

    one = api.post("/api/admin/submissions/999999/rejudge", headers=headers(admin))
    bulk = api.post(
        f"/api/admin/contests/{contest.id}/problems/{loose.id}/rejudge", headers=headers(admin)
    )

    assert (one.status_code, bulk.status_code) == (404, 404)


def test_students_cannot_rejudge(api: TestClient, db: Session) -> None:
    response = api.post("/api/admin/submissions/1/rejudge", headers=headers(make_user(db)))

    assert response.status_code == 403
