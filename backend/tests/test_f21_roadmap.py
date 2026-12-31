"""F21: the learning roadmap, the library loader and Vietnamese problem texts."""

import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Contest, Problem, Roadmap, Testcase, User
from app.services.practice import practice_contest_id
from app.services.testcase_storage import parse_testcase_zip
from scripts.load_library import read_roadmap, run_load_library
from tests.factories import attach, headers, make_contest, make_problem, make_submission, make_user

LIBRARY = Path(__file__).resolve().parents[2] / "data" / "library"
if not LIBRARY.is_dir():
    pytest.skip("data/library not found", allow_module_level=True)
FOLDERS = sorted(path for path in (LIBRARY / "problems").iterdir() if path.is_dir())


@pytest.fixture
def small_library(tmp_path: Path) -> Path:
    """Two real problems, so that tests of the loader stay fast."""
    library = tmp_path / "library"
    (library / "problems").mkdir(parents=True)
    for code in ("A_PLUS_B", "LEAP_YEAR"):
        (library / "problems" / code).symlink_to(LIBRARY / "problems" / code)
    (library / "roadmap.yaml").write_text(
        """
levels:
  - {title: One, title_vi: Một, description: d, description_vi: d, groups: [
      {title: G, title_vi: N, topics: [
        {slug: add, title: Add, title_vi: Cộng, description: d, description_vi: d,
         problems: [A_PLUS_B]}]}]}
  - {title: Two, title_vi: Hai, description: d, description_vi: d, groups: [
      {title: G, title_vi: N, topics: [
        {slug: years, title: Years, title_vi: Năm, description: d, description_vi: d,
         problems: [LEAP_YEAR]}]}]}
""",
        encoding="utf-8",
    )
    return library


def _load(db: Session, library: Path, tmp_path: Path):
    return run_load_library(db, library, tmp_path / "problems")


# --- the data in the repository ---


def test_every_library_problem_is_in_the_roadmap_once() -> None:
    codes = [code for topic in read_roadmap(LIBRARY).topics() for code in topic.problems]
    assert sorted(codes) == [folder.name for folder in FOLDERS]


def _facts(markdown: str) -> tuple[list[str], set[str]]:
    code = r"`[^`]+`"
    numbers = re.findall(r"\d+(?:\^\d+)?", re.sub(code, "", markdown))
    return sorted(re.findall(code, markdown)), set(numbers) - {"0", "1"}


@pytest.mark.parametrize("folder", FOLDERS, ids=lambda folder: folder.name)
def test_translation_has_the_same_limits_and_code(folder: Path) -> None:
    english = (folder / "statement.md").read_text(encoding="utf-8")
    vietnamese = (folder / "statement.vi.md").read_text(encoding="utf-8")
    assert _facts(vietnamese) == _facts(english)


# --- the loader ---


def test_the_whole_library_loads(db: Session, tmp_path: Path) -> None:
    summary = _load(db, LIBRARY, tmp_path)
    assert summary.problems_created == len(FOLDERS)
    assert db.scalar(select(func.count()).select_from(User)) == 0
    assert db.scalars(select(Contest.code)).all() == ["practice"]
    assert db.scalar(select(func.count()).where(Problem.title_vi == "")) == 0
    problem = db.scalar(select(Problem).where(Problem.code == "LIS"))
    tests = db.scalars(select(Testcase).where(Testcase.problem_id == problem.id)).all()
    stored = parse_testcase_zip((LIBRARY / "problems" / "LIS" / "tests.zip").read_bytes())
    assert len(tests) == len(stored)
    assert (tmp_path / "problems" / tests[0].input_path).read_bytes() == stored[0].input


def test_loading_again_keeps_admin_edits_and_restores_files(db, small_library, tmp_path) -> None:
    _load(db, small_library, tmp_path)
    problem = db.scalar(select(Problem).where(Problem.code == "A_PLUS_B"))
    problem.title = "My title"
    lost = tmp_path / "problems" / str(problem.id) / "tests" / "2.out"
    content = lost.read_bytes()
    lost.unlink()

    summary = _load(db, small_library, tmp_path)

    assert (summary.problems_created, summary.testcase_files_written) == (0, 1)
    assert lost.read_bytes() == content
    assert problem.title == "My title"
    assert db.scalar(select(func.count()).select_from(Roadmap)) == 1


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [("[LEAP_YEAR]", "[A_PLUS_B]", "listed twice"), ("[LEAP_YEAR]", "[NOPE]", "no folder")],
)
def test_a_wrong_roadmap_is_refused(small_library: Path, old, new, message) -> None:
    path = small_library / "roadmap.yaml"
    path.write_text(path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        read_roadmap(small_library)


# --- the API ---


def test_roadmap_needs_login_and_is_empty_at_first(api: TestClient, db: Session) -> None:
    assert api.get("/api/roadmap").status_code == 401
    student = headers(make_user(db))
    assert api.get("/api/roadmap", headers=student).json() == {"contest_id": None, "levels": []}


def test_roadmap_shows_own_progress(api, db, small_library, tmp_path) -> None:
    _load(db, small_library, tmp_path)
    user, other = make_user(db), make_user(db)
    contest = db.get(Contest, practice_contest_id(db))
    problem = db.scalar(select(Problem).where(Problem.code == "A_PLUS_B"))
    make_submission(db, user, contest, problem, status="AC", score=100, max_points=100)

    body = api.get("/api/roadmap", headers=headers(user)).json()
    first = body["levels"][0]["groups"][0]["topics"][0]
    assert body["contest_id"] == contest.id
    assert [level["title_vi"] for level in body["levels"]] == ["Một", "Hai"]
    assert first["slug"] == "add"
    assert first["problems"][0] == {
        "id": problem.id,
        "code": "A_PLUS_B",
        "title": "A plus B",
        "title_vi": "A cộng B",
        "level": "easy",
        "max_points": 100,
        "points_earned": 100,
        "is_complete": True,
    }
    theirs = api.get("/api/roadmap", headers=headers(other)).json()
    assert theirs["levels"][0]["groups"][0]["topics"][0]["problems"][0]["points_earned"] == 0


def test_practice_list_follows_the_roadmap(api, db, small_library, tmp_path) -> None:
    path = small_library / "roadmap.yaml"
    text = path.read_text(encoding="utf-8")
    student = headers(make_user(db))

    def codes() -> list[str]:
        _load(db, small_library, tmp_path)
        return [
            item["code"]
            for item in api.get("/api/practice/problems", headers=student).json()["items"]
        ]

    assert codes() == ["A_PLUS_B", "LEAP_YEAR"]
    swapped = (
        text.replace("A_PLUS_B", "TMP").replace("LEAP_YEAR", "A_PLUS_B").replace("TMP", "LEAP_YEAR")
    )
    path.write_text(swapped, encoding="utf-8")
    assert codes() == ["LEAP_YEAR", "A_PLUS_B"]


def test_roadmap_hides_problems_taken_out_of_practice(api, db, small_library, tmp_path) -> None:
    _load(db, small_library, tmp_path)
    admin = headers(make_user(db, role="admin"))
    problem = db.scalar(select(Problem).where(Problem.code == "A_PLUS_B"))
    api.patch(f"/api/admin/problems/{problem.id}", json={"is_practice": False}, headers=admin)

    levels = api.get("/api/roadmap", headers=admin).json()["levels"]
    assert [(level["position"], level["title"]) for level in levels] == [(1, "Two")]


# --- Vietnamese texts of any problem ---


def test_admin_adds_a_translation_and_students_get_it(api, db) -> None:
    admin, student = headers(make_user(db, role="admin")), headers(make_user(db))
    contest, problem = make_contest(db), make_problem(db, title="Sum")
    attach(db, contest, problem)
    url = f"/api/contests/{contest.id}/problems"
    assert api.get(url, headers=student).json()["items"][0]["title_vi"] == ""

    fields = {"title_vi": "Tính tổng", "statement_vi_md": "In ra tổng."}
    saved = api.patch(f"/api/admin/problems/{problem.id}", json=fields, headers=admin).json()

    assert saved["title"] == "Sum"
    detail = api.get(f"{url}/{problem.id}", headers=student).json()
    assert {name: detail[name] for name in fields} == fields
    found = api.get(url, params={"search": "tính"}, headers=student).json()
    assert found["total"] == 1
