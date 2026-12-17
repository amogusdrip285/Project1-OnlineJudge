"""F10 sample block, F11 plagiarism jobs, F12 personal stats, F13 announcements."""

from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update
from sqlalchemy.orm import Session

from app.config import Settings
from app.models import PlagiarismJob, PlagiarismPair, SubmissionResult, User
from scripts import cleanup_test_runs
from tests.factories import (
    attach,
    headers,
    make_contest,
    make_participant,
    make_problem,
    make_result,
    make_submission,
    make_testcase,
    make_user,
)


@pytest.fixture
def admin(db: Session) -> User:
    return make_user(db, role="admin")


# --- F10 sample block in submission detail ---


def test_sample_tests_show_input_expected_output_hidden_tests_show_nothing(
    api: TestClient, db: Session, settings: Settings
) -> None:
    student, contest, problem = make_user(db), make_contest(db), make_problem(db)
    attach(db, contest, problem)
    sample, hidden = make_testcase(db, problem, 1, is_sample=True), make_testcase(db, problem, 2)
    base = Path(settings.problems_dir)
    for path, content in ((sample.input_path, "3 5\n"), (sample.output_path, "8\n")):
        (base / path).parent.mkdir(parents=True, exist_ok=True)
        (base / path).write_text(content, newline="\n")
    sub = make_submission(db, student, contest, problem, status="WA")
    make_result(db, sub, sample, "WA")
    make_result(db, sub, hidden, "AC")
    db.execute(
        update(SubmissionResult)
        .where(SubmissionResult.testcase_id == sample.id)
        .values(output_preview="7\n")
    )

    results = api.get(f"/api/submissions/{sub.id}", headers=headers(student)).json()["results"]

    assert results[0]["is_sample"] is True
    assert results[0]["sample"] == {"input": "3 5\n", "expected": "8\n", "output": "7\n"}
    assert (results[1]["is_sample"], results[1]["sample"]) == (False, None)


# --- F11 plagiarism ---


def test_plagiarism_job_queue_and_report(api: TestClient, db: Session, admin: User) -> None:
    contest, problem = make_contest(db), make_problem(db)
    attach(db, contest, problem)
    ann, bob, cat = (make_user(db, username=f"plg_{n}") for n in ("ann", "bob", "cat"))
    sub_a, sub_b, sub_c = (make_submission(db, u, contest, problem) for u in (ann, bob, cat))

    created = api.post(
        f"/api/admin/contests/{contest.id}/problems/{problem.id}/plagiarism",
        headers=headers(admin),
    )
    job_id = created.json()["job_id"]
    pending = api.get(f"/api/admin/plagiarism/{job_id}", headers=headers(admin)).json()
    # The judge (B) would do this part:
    db.add_all(
        [
            PlagiarismPair(
                job_id=job_id, submission_a=sub_a.id, submission_b=sub_b.id, similarity=0.61
            ),
            PlagiarismPair(
                job_id=job_id, submission_a=sub_b.id, submission_b=sub_c.id, similarity=0.93
            ),
        ]
    )
    finished = datetime(2026, 11, 20, 10, 0, tzinfo=UTC)
    db.execute(
        update(PlagiarismJob)
        .where(PlagiarismJob.id == job_id)
        .values(status="DONE", finished_at=finished)
    )
    report = api.get(f"/api/admin/plagiarism/{job_id}", headers=headers(admin)).json()

    assert created.status_code == 202
    assert pending == {
        "id": job_id,
        "status": "PENDING",
        "error": None,
        "finished_at": None,
        "pairs": [],
    }
    assert report["status"] == "DONE"
    assert report["finished_at"] == "2026-11-20T10:00:00Z"
    assert report["pairs"] == [
        {
            "similarity": 0.93,
            "a": {"submission_id": sub_b.id, "username": "plg_bob"},
            "b": {"submission_id": sub_c.id, "username": "plg_cat"},
        },
        {
            "similarity": 0.61,
            "a": {"submission_id": sub_a.id, "username": "plg_ann"},
            "b": {"submission_id": sub_b.id, "username": "plg_bob"},
        },
    ]


def test_plagiarism_reuses_an_unfinished_job(api: TestClient, db: Session, admin: User) -> None:
    contest, problem = make_contest(db), make_problem(db)
    attach(db, contest, problem)
    url = f"/api/admin/contests/{contest.id}/problems/{problem.id}/plagiarism"

    first = api.post(url, headers=headers(admin)).json()["job_id"]
    second = api.post(url, headers=headers(admin)).json()["job_id"]
    db.execute(update(PlagiarismJob).where(PlagiarismJob.id == first).values(status="DONE"))
    third = api.post(url, headers=headers(admin)).json()["job_id"]

    assert first == second
    assert third != first


def test_plagiarism_not_found(api: TestClient, db: Session, admin: User) -> None:
    contest = make_contest(db)

    job = api.get("/api/admin/plagiarism/999999", headers=headers(admin))
    create = api.post(
        f"/api/admin/contests/{contest.id}/problems/999999/plagiarism", headers=headers(admin)
    )

    assert (job.status_code, create.status_code) == (404, 404)


# --- F12 personal stats ---


def test_my_stats(api: TestClient, db: Session) -> None:
    me, other = make_user(db), make_user(db)
    contest, add, sub = make_contest(db), make_problem(db), make_problem(db)
    now = datetime.now(UTC)
    for status, language, problem, when in (
        ("AC", "cpp17", add, now),
        ("AC", "cpp17", add, now),  # same problem twice: solved once
        ("WA", "python3", sub, now),
        ("PENDING", "cpp17", sub, now),  # not judged: no verdict yet
        ("AC", "cpp17", sub, now - timedelta(days=200)),  # too old for activity
    ):
        make_submission(db, me, contest, problem, status=status, language=language, created_at=when)
    make_submission(db, other, contest, add, status="AC")

    body = api.get("/api/users/me/stats", headers=headers(me)).json()

    assert body["solved_count"] == 2
    assert body["submission_count"] == 5
    assert body["by_verdict"] == {"AC": 3, "WA": 1}
    assert body["by_language"] == {"cpp17": 4, "python3": 1}
    assert len(body["activity"]) == 1
    assert body["activity"][0]["count"] == 4


def test_stats_of_new_user_are_empty(api: TestClient, db: Session) -> None:
    body = api.get("/api/users/me/stats", headers=headers(make_user(db))).json()

    assert body == {
        "solved_count": 0,
        "submission_count": 0,
        "by_verdict": {},
        "by_language": {},
        "activity": [],
    }


def test_activity_dates_are_in_vietnam_time(api: TestClient, db: Session) -> None:
    me, contest, problem = make_user(db), make_contest(db), make_problem(db)
    # 20:00 UTC yesterday is 03:00 today in Asia/Ho_Chi_Minh (UTC+7).
    utc_evening = (datetime.now(UTC) - timedelta(days=1)).replace(hour=20, minute=0)
    make_submission(db, me, contest, problem, status="WA", created_at=utc_evening)

    activity = api.get("/api/users/me/stats", headers=headers(me)).json()["activity"]

    assert activity == [{"date": (utc_evening + timedelta(hours=7)).date().isoformat(), "count": 1}]


# --- F13 announcements ---


def test_announcements_create_list_delete(api: TestClient, db: Session, admin: User) -> None:
    contest, student = make_contest(db), make_user(db)
    url = f"/api/admin/contests/{contest.id}/announcements"

    first = api.post(url, json={"title": "Fix", "body_md": "Test 3 fixed"}, headers=headers(admin))
    second = api.post(
        url, json={"title": "Hint", "body_md": "Use **long long**"}, headers=headers(admin)
    )
    listed = api.get(f"/api/contests/{contest.id}/announcements", headers=headers(student))
    deleted = api.delete(f"/api/admin/announcements/{first.json()['id']}", headers=headers(admin))
    after = api.get(f"/api/contests/{contest.id}/announcements", headers=headers(student))

    assert first.status_code == second.status_code == 201
    assert set(first.json()) == {"id", "title", "body_md", "created_at"}
    assert [a["title"] for a in listed.json()] == ["Hint", "Fix"]  # newest first
    assert deleted.status_code == 204
    assert [a["title"] for a in after.json()] == ["Hint"]


def test_announcement_errors(api: TestClient, db: Session, admin: User) -> None:
    contest = make_contest(db)

    blank = api.post(
        f"/api/admin/contests/{contest.id}/announcements",
        json={"title": "  ", "body_md": "x"},
        headers=headers(admin),
    )
    unknown_contest = api.post(
        "/api/admin/contests/999999/announcements",
        json={"title": "t", "body_md": "x"},
        headers=headers(admin),
    )
    unknown = api.delete("/api/admin/announcements/999999", headers=headers(admin))
    student = api.post(
        f"/api/admin/contests/{contest.id}/announcements",
        json={"title": "t", "body_md": "x"},
        headers=headers(make_user(db)),
    )

    assert blank.status_code == 400
    assert (unknown_contest.status_code, unknown.status_code) == (404, 404)
    assert student.status_code == 403


def test_private_contest_announcements_need_participation(api: TestClient, db: Session) -> None:
    contest = make_contest(db, is_public=False)
    insider = make_user(db)
    make_participant(db, contest, insider)
    url = f"/api/contests/{contest.id}/announcements"

    assert api.get(url, headers=headers(insider)).status_code == 200
    assert api.get(url, headers=headers(make_user(db))).status_code == 404


# --- startup cleanup script ---


def test_cleanup_script_uses_a_session(monkeypatch: pytest.MonkeyPatch, db: Session) -> None:
    class SessionFactory:
        def __call__(self):
            return self

        def __enter__(self):
            return db

        def __exit__(self, *_):
            return False

    monkeypatch.setattr(cleanup_test_runs, "SessionLocal", SessionFactory())

    cleanup_test_runs.main()  # runs without error against the test transaction
