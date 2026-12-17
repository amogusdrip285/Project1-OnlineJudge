"""F5: export contest scores to CSV (UTF-8 with BOM, one row per student, by username)."""

import csv
import io

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.services.export import export_filename
from tests.factories import (
    attach,
    headers,
    make_contest,
    make_participant,
    make_problem,
    make_submission,
    make_user,
)


def _rows(response) -> list[list[str]]:
    text = response.content.decode("utf-8")
    assert text.startswith("﻿")
    return list(csv.reader(io.StringIO(text[1:])))


def test_export_public_contest(api: TestClient, db: Session) -> None:
    contest = make_contest(db, code="exp_public")
    add, sub = make_problem(db, code="EXP_ADD"), make_problem(db, code="EXP_SUB")
    attach(db, contest, add, max_points=100, order_index=1)
    attach(db, contest, sub, max_points=50, order_index=2)
    zed = make_user(db, username="exp_zed", full_name="Nguyễn Văn Zed")
    amy = make_user(db, username="exp_amy", full_name="=HYPERLINK(1)")
    make_user(db, username="exp_idle")  # never submitted: not listed for a public contest
    make_submission(db, zed, contest, add, status="AC", score=100)
    make_submission(db, zed, contest, sub, status="PARTIAL", score=20, max_points=50)
    make_submission(db, amy, contest, sub, status="AC", score=50, max_points=50)

    response = api.get(
        f"/api/admin/contests/{contest.id}/export.csv",
        headers=headers(make_user(db, role="admin")),
    )

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/csv")
    assert response.headers["content-disposition"] == 'attachment; filename="exp_public_scores.csv"'
    assert _rows(response) == [
        ["username", "full_name", "EXP_ADD", "EXP_SUB", "total", "solved"],
        ["exp_amy", "'=HYPERLINK(1)", "0", "50", "50", "1"],  # formula neutralized
        ["exp_zed", "Nguyễn Văn Zed", "100", "20", "120", "1"],
    ]


def test_export_private_contest_lists_every_participant(api: TestClient, db: Session) -> None:
    contest = make_contest(db, is_public=False)
    problem = make_problem(db)
    attach(db, contest, problem)
    idle = make_user(db, username="exp_p_idle")
    make_participant(db, contest, idle)
    make_participant(db, contest, make_user(db, role="admin"))  # admins are left out

    response = api.get(
        f"/api/admin/contests/{contest.id}/export.csv",
        headers=headers(make_user(db, role="admin")),
    )

    assert _rows(response)[1:] == [["exp_p_idle", "Test User", "0", "0", "0"]]


def test_export_unknown_contest_is_404_and_students_get_403(api: TestClient, db: Session) -> None:
    admin, student = make_user(db, role="admin"), make_user(db)

    assert (
        api.get("/api/admin/contests/999999/export.csv", headers=headers(admin)).status_code == 404
    )
    assert api.get("/api/admin/contests/1/export.csv", headers=headers(student)).status_code == 403


def test_export_filename_is_header_safe() -> None:
    assert export_filename('a"b\r\nc') == "a_b__c_scores.csv"
