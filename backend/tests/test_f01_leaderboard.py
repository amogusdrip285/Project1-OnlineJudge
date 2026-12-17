"""F1 leaderboard and F8 problem stats."""

from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models import Contest, Problem, User
from tests.factories import (
    attach,
    headers,
    make_contest,
    make_participant,
    make_problem,
    make_submission,
    make_user,
)

T0 = datetime(2026, 11, 20, 9, 0, tzinfo=UTC)
MINUTE = timedelta(minutes=1)


@pytest.fixture
def contest(db: Session) -> Contest:
    return make_contest(db)


@pytest.fixture
def problems(db: Session, contest: Contest) -> list[Problem]:
    first = make_problem(db, code="LB_A")
    second = make_problem(db, code="LB_B")
    attach(db, contest, second, max_points=50, order_index=2)
    attach(db, contest, first, max_points=100, order_index=1)
    return [first, second]


def _submit(db, user, contest, problem, score, minutes, max_points=100, status=None):
    return make_submission(
        db,
        user,
        contest,
        problem,
        status=status or ("AC" if score == max_points else "PARTIAL" if score else "WA"),
        score=score,
        max_points=max_points,
        created_at=T0 + minutes * MINUTE,
    )


def _board(api: TestClient, contest: Contest, user: User, query: str = "") -> dict:
    response = api.get(f"/api/contests/{contest.id}/leaderboard{query}", headers=headers(user))
    assert response.status_code == 200, response.text
    return response.json()


def test_shape_cells_and_problem_order(
    api: TestClient, db: Session, contest: Contest, problems: list[Problem]
) -> None:
    first, second = problems
    alice = make_user(db, username="lb_alice", full_name="Alice")
    _submit(db, alice, contest, first, 70, 1)
    _submit(db, alice, contest, first, 100, 5)
    _submit(db, alice, contest, first, 40, 9)  # worse later attempt doesn't count

    body = _board(api, contest, alice)

    assert body["problems"] == [
        {"problem_id": first.id, "code": "LB_A", "max_points": 100},
        {"problem_id": second.id, "code": "LB_B", "max_points": 50},
    ]
    assert body["items"] == [
        {
            "rank": 1,
            "user": {"id": alice.id, "username": "lb_alice", "full_name": "Alice"},
            "total_score": 100,
            "solved_count": 1,
            "last_improvement_at": "2026-11-20T09:05:00Z",
            "cells": [
                {"problem_id": first.id, "score": 100, "attempts": 3},
                {"problem_id": second.id, "score": 0, "attempts": 0},
            ],
        }
    ]
    assert (body["page"], body["size"], body["total"]) == (1, 50, 1)


def test_ranking_total_then_earliest_improvement_then_ties(
    api: TestClient, db: Session, contest: Contest, problems: list[Problem]
) -> None:
    first, second = problems
    top = make_user(db, username="lb_top")
    early = make_user(db, username="lb_early")
    tie_b = make_user(db, username="lb_tie_b")
    tie_a = make_user(db, username="lb_tie_a")
    zero = make_user(db, username="lb_zero")
    _submit(db, top, contest, first, 100, 10)
    _submit(db, top, contest, second, 50, 20, max_points=50)
    _submit(db, early, contest, first, 100, 3)
    _submit(db, tie_a, contest, first, 100, 7)
    _submit(db, tie_b, contest, first, 100, 7)
    _submit(db, zero, contest, first, 0, 1)

    items = _board(api, contest, top)["items"]

    assert [(i["user"]["username"], i["rank"]) for i in items] == [
        ("lb_top", 1),
        ("lb_early", 2),
        ("lb_tie_a", 3),  # same total and time: same rank, ordered by username
        ("lb_tie_b", 3),
        ("lb_zero", 5),
    ]
    assert items[-1]["last_improvement_at"] is None


def test_admins_and_users_without_submissions_are_not_listed(
    api: TestClient, db: Session, contest: Contest, problems: list[Problem]
) -> None:
    admin = make_user(db, role="admin")
    _submit(db, admin, contest, problems[0], 100, 1)
    make_user(db)

    assert _board(api, contest, admin)["items"] == []


def test_pagination(
    api: TestClient, db: Session, contest: Contest, problems: list[Problem]
) -> None:
    for index in range(3):
        _submit(db, make_user(db, username=f"lb_page{index}"), contest, problems[0], 10, index)

    body = _board(api, contest, make_user(db), "?page=2&size=2")

    assert body["total"] == 3
    assert [item["rank"] for item in body["items"]] == [3]


def test_hidden_leaderboard_is_403_for_students_only(api: TestClient, db: Session) -> None:
    contest = make_contest(db, show_leaderboard=False)

    student = api.get(f"/api/contests/{contest.id}/leaderboard", headers=headers(make_user(db)))
    admin = api.get(
        f"/api/contests/{contest.id}/leaderboard", headers=headers(make_user(db, role="admin"))
    )

    assert student.status_code == 403
    assert student.json()["error"]["code"] == "LEADERBOARD_HIDDEN"
    assert admin.status_code == 200


def test_private_contest_leaderboard_is_404_for_outsiders(api: TestClient, db: Session) -> None:
    contest = make_contest(db, is_public=False)
    insider = make_user(db)
    make_participant(db, contest, insider)
    url = f"/api/contests/{contest.id}/leaderboard"

    assert api.get(url, headers=headers(make_user(db))).status_code == 404
    assert api.get(url, headers=headers(insider)).status_code == 200


# --- F8 problem stats ---


def test_problem_list_has_solved_and_attempted_counts(
    api: TestClient, db: Session, contest: Contest, problems: list[Problem]
) -> None:
    first, second = problems
    solver, trier = make_user(db), make_user(db)
    _submit(db, solver, contest, first, 40, 1)
    _submit(db, solver, contest, first, 100, 2)
    _submit(db, trier, contest, first, 40, 3)
    _submit(db, trier, contest, first, 0, 4)
    _submit(db, make_user(db, role="admin"), contest, first, 100, 5)  # admins don't count

    body = api.get(f"/api/contests/{contest.id}/problems", headers=headers(solver)).json()
    by_id = {item["id"]: item for item in body["items"]}

    assert (by_id[first.id]["solved_count"], by_id[first.id]["attempted_count"]) == (1, 2)
    assert (by_id[second.id]["solved_count"], by_id[second.id]["attempted_count"]) == (0, 0)


def test_private_leaderboard_lists_current_participants_only(api: TestClient, db: Session) -> None:
    contest = make_contest(db, is_public=False)
    problem = make_problem(db)
    attach(db, contest, problem)
    stays, removed = make_user(db, username="lb_stays"), make_user(db, username="lb_removed")
    make_participant(db, contest, stays)
    _submit(db, stays, contest, problem, 10, 1)
    _submit(db, removed, contest, problem, 100, 2)  # submitted, then left the contest

    items = _board(api, contest, stays)["items"]

    assert [item["user"]["username"] for item in items] == ["lb_stays"]
