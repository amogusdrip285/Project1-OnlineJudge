"""F22: the user's own history, and who solved a problem."""

from datetime import timedelta

import pytest

from app.constants import PRACTICE_CONTEST_CODE
from app.services.contests import utc_now
from tests.factories import (
    attach,
    headers,
    make_contest,
    make_problem,
    make_submission,
    make_user,
)


@pytest.fixture
def contest(db):
    return make_contest(db, title="Week 1")


@pytest.fixture
def problem(db, contest):
    problem = make_problem(db, title="Add", title_vi="Phép cộng")
    attach(db, contest, problem)
    return problem


def _results(contest, problem, part="submissions"):
    return f"/api/contests/{contest.id}/problems/{problem.id}/{part}"


def _judged(status, passed, total=10, time_ms=20, **fields):
    return {
        "status": status,
        "score": passed * 100 // total if total else 0,
        "tests_passed": passed,
        "tests_total": total,
        "time_ms": time_ms,
        "memory_kb": 3000,
        **fields,
    }


# --- own history ---


def test_history_covers_all_contests_but_only_the_user(api, db, contest, problem) -> None:
    user, other = make_user(db), make_user(db)
    second = make_contest(db, code=PRACTICE_CONTEST_CODE, title="Practice")
    old = make_submission(db, user, contest, problem)
    new = make_submission(db, user, second, problem)
    make_submission(db, other, contest, problem)

    body = api.get("/api/submissions", headers=headers(user)).json()

    assert [item["id"] for item in body["items"]] == [new.id, old.id]
    assert body["total"] == 2
    assert body["items"][0]["contest_code"] == PRACTICE_CONTEST_CODE
    assert body["items"][1]["contest_title"] == "Week 1"


def test_history_filters(api, db, contest, problem) -> None:
    user = make_user(db)
    accepted = make_submission(db, user, contest, problem, **_judged("AC", 10))
    python = make_submission(db, user, contest, problem, language="python3", **_judged("TLE", 4))

    def ids(query: str) -> list[int]:
        response = api.get(f"/api/submissions?{query}", headers=headers(user))
        return [item["id"] for item in response.json()["items"]]

    assert ids("status=AC") == [accepted.id]
    assert ids("language=python3") == [python.id]
    assert ids("search=phép") == [python.id, accepted.id]
    assert ids("search=100%25") == []
    assert ids("size=1&page=2") == [accepted.id]


@pytest.mark.parametrize("query", ["status=NOPE", "language=cobol", "search=%00", "size=0"])
def test_history_rejects_bad_filters(api, db, query) -> None:
    response = api.get(f"/api/submissions?{query}", headers=headers(make_user(db)))
    assert response.status_code == 400


def test_history_needs_a_login(api) -> None:
    assert api.get("/api/submissions").status_code == 401


# --- results of one problem ---


def test_results_show_everyone_without_code(api, db, contest, problem) -> None:
    me, other = make_user(db), make_user(db, username="f22_other", full_name="Tran B")
    mine = make_submission(db, me, contest, problem, **_judged("AC", 10))
    theirs = make_submission(db, other, contest, problem, source_code="SECRET", **_judged("WA", 7))

    response = api.get(_results(contest, problem), headers=headers(me))

    first, second = response.json()["items"]
    assert (first["id"], first["username"], first["full_name"]) == (
        theirs.id,
        "f22_other",
        "Tran B",
    )
    assert (first["status"], first["tests_passed"], first["tests_total"]) == ("WA", 7, 10)
    assert (first["can_open"], second["can_open"]) == (False, True)
    assert second["id"] == mine.id
    assert "SECRET" not in response.text
    # and the row really can't be opened
    assert api.get(f"/api/submissions/{theirs.id}", headers=headers(me)).status_code == 404


def test_results_filter_by_status(api, db, contest, problem) -> None:
    user = make_user(db)
    make_submission(db, user, contest, problem, **_judged("AC", 10))
    failed = make_submission(db, user, contest, problem, **_judged("CE", 0, 0, None))
    body = api.get(_results(contest, problem) + "?status=CE", headers=headers(user)).json()
    assert [item["id"] for item in body["items"]] == [failed.id]
    assert body["total"] == 1


def test_stats(api, db, contest, problem) -> None:
    fast, slow, stuck = (make_user(db, username=f"f22_{n}") for n in ("fast", "slow", "stuck"))
    make_submission(db, slow, contest, problem, **_judged("AC", 10, time_ms=90))
    make_submission(db, fast, contest, problem, **_judged("AC", 10, time_ms=50))
    make_submission(db, fast, contest, problem, **_judged("AC", 10, time_ms=30))
    make_submission(db, stuck, contest, problem, **_judged("WA", 3, time_ms=5))
    make_submission(db, stuck, contest, problem)  # still waiting

    body = api.get(_results(contest, problem, "stats"), headers=headers(stuck)).json()

    assert body["submission_count"] == 5
    assert (body["solved_count"], body["attempted_count"]) == (2, 3)
    assert body["by_verdict"] == {"AC": 3, "WA": 1}
    assert [(row["username"], row["time_ms"]) for row in body["fastest"]] == [
        ("f22_fast", 30),
        ("f22_slow", 90),
    ]


def test_stats_of_an_untouched_problem(api, db, contest, problem) -> None:
    body = api.get(_results(contest, problem, "stats"), headers=headers(make_user(db))).json()
    assert body == {
        "submission_count": 0,
        "solved_count": 0,
        "attempted_count": 0,
        "by_verdict": {},
        "fastest": [],
    }


def test_admins_count_in_practice_but_not_in_a_contest(api, db, contest, problem) -> None:
    admin, student = make_user(db, role="admin"), make_user(db)
    practice = make_contest(db, code=PRACTICE_CONTEST_CODE, show_leaderboard=False)
    attach(db, practice, problem)
    for place in (contest, practice):
        make_submission(db, admin, place, problem, **_judged("AC", 10))

    def total(place) -> int:
        return api.get(_results(place, problem), headers=headers(student)).json()["total"]

    assert (total(contest), total(practice)) == (0, 1)
    listed = api.get("/api/practice/problems", headers=headers(student)).json()["items"]
    assert [item["solved_count"] for item in listed] == [1]


@pytest.mark.parametrize("part", ["submissions", "stats"])
def test_results_follow_the_rules_of_the_contest(api, db, problem, part) -> None:
    student, admin = make_user(db), make_user(db, role="admin")
    hidden = make_contest(db, show_leaderboard=False)
    later = make_contest(db, start_time=utc_now() + timedelta(days=1))
    private = make_contest(db, is_public=False)
    for place in (hidden, later, private):
        attach(db, place, problem)

    def status(place, user) -> int:
        return api.get(_results(place, problem, part), headers=headers(user)).status_code

    assert [status(place, student) for place in (hidden, later, private)] == [403, 403, 404]
    assert [status(place, admin) for place in (hidden, later, private)] == [200, 200, 200]
    unattached = make_problem(db)
    assert status(hidden, admin) == 200
    assert api.get(_results(hidden, unattached, part), headers=headers(admin)).status_code == 404
