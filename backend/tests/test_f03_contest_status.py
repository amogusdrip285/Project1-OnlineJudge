"""F3: contest status, server_time, and the student time window (admins never blocked)."""

from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models import Contest
from app.services.contests import contest_status
from tests.factories import attach, headers, make_contest, make_problem, make_user

NOW = datetime(2026, 12, 17, 12, 0, tzinfo=UTC)
HOUR = timedelta(hours=1)
SOURCE = {"language": "cpp17", "source_code": "int main() {}"}


@pytest.mark.parametrize(
    ("start", "end", "expected"),
    [
        (None, None, "running"),
        (NOW + HOUR, None, "upcoming"),
        (NOW - HOUR, NOW + HOUR, "running"),
        (NOW - 2 * HOUR, NOW - HOUR, "ended"),
        (None, NOW - HOUR, "ended"),
        (NOW, NOW + HOUR, "running"),  # the start instant itself is running
        (NOW - HOUR, NOW, "running"),  # so is the end instant
    ],
)
def test_contest_status(start, end, expected) -> None:
    contest = Contest(code="c", title="t", start_time=start, end_time=end)

    assert contest_status(contest, NOW) == expected


def _contest(db: Session, start: datetime | None, end: datetime | None):
    contest = make_contest(db, start_time=start, end_time=end)
    problem = make_problem(db)
    attach(db, contest, problem)
    return contest, problem


def test_list_and_detail_include_status_and_server_time(api: TestClient, db: Session) -> None:
    now = datetime.now(UTC)
    contest, _ = _contest(db, now + HOUR, None)
    student = make_user(db)

    detail = api.get(f"/api/contests/{contest.id}", headers=headers(student)).json()

    assert detail["status"] == "upcoming"
    server_time = datetime.fromisoformat(detail["server_time"])
    assert abs(server_time - now) < timedelta(minutes=1)


def test_upcoming_contest_hides_problems_from_students(api: TestClient, db: Session) -> None:
    contest, problem = _contest(db, datetime.now(UTC) + HOUR, None)
    student = make_user(db)
    base = f"/api/contests/{contest.id}/problems"

    listing = api.get(base, headers=headers(student))
    detail = api.get(f"{base}/{problem.id}", headers=headers(student))
    submit = api.post(f"{base}/{problem.id}/submit", json=SOURCE, headers=headers(student))
    run = api.post(f"{base}/{problem.id}/run", json=SOURCE, headers=headers(student))

    for response in (listing, detail, submit, run):
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "CONTEST_NOT_STARTED"


def test_ended_contest_shows_problems_but_refuses_submit_and_run(
    api: TestClient, db: Session
) -> None:
    now = datetime.now(UTC)
    contest, problem = _contest(db, now - 2 * HOUR, now - HOUR)
    student = make_user(db)
    base = f"/api/contests/{contest.id}/problems"

    assert api.get(base, headers=headers(student)).status_code == 200
    assert api.get(f"{base}/{problem.id}", headers=headers(student)).status_code == 200
    submit = api.post(f"{base}/{problem.id}/submit", json=SOURCE, headers=headers(student))
    run = api.post(f"{base}/{problem.id}/run", json=SOURCE, headers=headers(student))

    for response in (submit, run):
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "CONTEST_ENDED"


def test_admins_are_never_blocked(api: TestClient, db: Session) -> None:
    now = datetime.now(UTC)
    upcoming, problem = _contest(db, now + HOUR, None)
    ended, ended_problem = _contest(db, now - 2 * HOUR, now - HOUR)
    admin = make_user(db, role="admin")

    listing = api.get(f"/api/contests/{upcoming.id}/problems", headers=headers(admin))
    submit = api.post(
        f"/api/contests/{ended.id}/problems/{ended_problem.id}/submit",
        json=SOURCE,
        headers=headers(admin),
    )

    assert listing.status_code == 200
    assert submit.status_code == 201
    assert problem.id in [item["id"] for item in listing.json()["items"]]


def test_unknown_problem_is_404_before_the_time_check(api: TestClient, db: Session) -> None:
    contest, _ = _contest(db, datetime.now(UTC) + HOUR, None)

    response = api.get(
        f"/api/contests/{contest.id}/problems/999999", headers=headers(make_user(db))
    )

    assert response.status_code == 404
