"""F5: contest scores as CSV for Excel (UTF-8 with BOM so Vietnamese names show correctly)."""

import csv
import io
import re

from sqlalchemy.orm import Session

from app.errors import AppError
from app.models import Contest
from app.services.leaderboard import compute_standings, contest_problems, student_participants

UTF8_BOM = "﻿"
# Excel runs cells starting with these as formulas (CSV injection); prefix them with a quote.
FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")
SAFE_FILENAME = re.compile(r"[^A-Za-z0-9_-]")


def _cell(text: str) -> str:
    return "'" + text if text.startswith(FORMULA_PREFIXES) else text


def export_filename(contest_code: str) -> str:
    return f"{SAFE_FILENAME.sub('_', contest_code)}_scores.csv"


def export_scores_csv(db: Session, contest_id: int) -> tuple[str, str]:
    """(filename, csv text). Columns: username, full_name, one per problem code, total, solved.
    One row per participant (or per student who submitted, for public contests), by username."""
    contest = db.get(Contest, contest_id)
    if contest is None:
        raise AppError(404, "NOT_FOUND", "Contest not found")
    problems = contest_problems(db, contest_id)
    standings = compute_standings(db, contest_id, problems, student_participants(db, contest))

    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\r\n")
    writer.writerow(
        ["username", "full_name", *(_cell(p.code) for p in problems), "total", "solved"]
    )
    for standing in sorted(standings, key=lambda s: s.user.username):
        writer.writerow(
            [
                _cell(standing.user.username),
                _cell(standing.user.full_name),
                *(cell.score for cell in standing.cells),
                standing.total_score,
                standing.solved_count,
            ]
        )
    return export_filename(contest.code), UTF8_BOM + buffer.getvalue()
