"""Load the problem library and the learning roadmap (F21) from data/library.

Unlike the demo seed this is also meant for a real installation: it adds no users and no contests.
Safe to run again: a problem that exists already is never changed (admin edits survive; only its
missing testcase files are restored), while the roadmap is replaced by the one in roadmap.yaml.
To take a problem out of the roadmap for good, switch off "practice" for it in the admin pages.

    python -m scripts.load_library            # inside the backend container
"""

import logging
from dataclasses import dataclass
from pathlib import Path

import yaml
from sqlalchemy import bindparam, select, text, update
from sqlalchemy.orm import Session

from app.config import get_settings
from app.db import SessionLocal
from app.models import ContestProblem, Problem, Roadmap, Testcase
from app.schemas.admin import ProblemCreate
from app.schemas.roadmap import RoadmapContent
from app.services.practice import practice_contest_id, sync_practice_link
from app.services.roadmap import ROADMAP_CODE
from app.services.testcase_storage import UploadedTest, parse_testcase_zip, testcase_paths
from scripts.seed import SEED_LOCK_KEY, read_optional

logger = logging.getLogger("load_library")


@dataclass(frozen=True)
class LibrarySummary:
    problems_created: int
    problems_kept: int
    testcase_files_written: int
    topics: int


def read_roadmap(library_dir: Path) -> RoadmapContent:
    """The roadmap, checked: every topic and problem appears once and every problem exists."""
    data = yaml.safe_load((library_dir / "roadmap.yaml").read_text(encoding="utf-8"))
    content = RoadmapContent.model_validate(data)
    slugs = [topic.slug for topic in content.topics()]
    codes = [code for topic in content.topics() for code in topic.problems]
    for name, values in (("topic", slugs), ("problem", codes)):
        repeated = sorted({value for value in values if values.count(value) > 1})
        if repeated:
            raise ValueError(f"roadmap.yaml: {name} listed twice: {repeated}")
    missing = [code for code in codes if not (library_dir / "problems" / code).is_dir()]
    if missing:
        raise ValueError(f"roadmap.yaml: no folder in problems/ for {missing}")
    return content


def _read_tests(folder: Path) -> list[UploadedTest]:
    return parse_testcase_zip((folder / "tests.zip").read_bytes())


def _create_problem(db: Session, folder: Path) -> Problem:
    meta = yaml.safe_load((folder / "problem.yaml").read_text(encoding="utf-8"))
    sample_count = meta.pop("sample_count")
    if meta["code"] != folder.name:
        raise ValueError(f"{folder}: folder name must equal code {meta['code']!r}")
    # The same rules as for a problem made in the admin pages.
    body = ProblemCreate(
        **meta,
        statement_md=(folder / "statement.md").read_text(encoding="utf-8"),
        statement_vi_md=read_optional(folder / "statement.vi.md"),
        is_practice=True,
    )
    problem = Problem(**body.model_dump())
    db.add(problem)
    db.flush()
    sync_practice_link(db, problem)
    for test in _read_tests(folder):
        input_path, output_path = testcase_paths(problem.id, test.order_index)
        db.add(
            Testcase(
                problem_id=problem.id,
                order_index=test.order_index,
                input_path=input_path,
                output_path=output_path,
                is_sample=test.order_index <= sample_count,
            )
        )
    db.flush()
    return problem


def _write_tests(
    db: Session, folder: Path, problem: Problem, problems_dir: Path, *, is_new: bool
) -> int:
    """Write the testcase files: all of a new problem, only the missing ones of an old one."""
    wanted = {}
    for row in db.scalars(select(Testcase).where(Testcase.problem_id == problem.id)):
        for part, path in (("input", row.input_path), ("output", row.output_path)):
            # New problems always overwrite: a file left over from an older database may differ.
            if is_new or not (problems_dir / path).is_file():
                wanted[row.order_index, part] = problems_dir / path
    if not wanted:
        return 0
    contents = {
        (test.order_index, part): getattr(test, part)
        for test in _read_tests(folder)
        for part in ("input", "output")
    }
    written = 0
    for key, target in wanted.items():
        if key in contents:  # an admin may have uploaded more tests than the library has
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(contents[key])
            written += 1
    return written


def run_load_library(db: Session, library_dir: Path, problems_dir: Path) -> LibrarySummary:
    """Load everything inside the caller's transaction (the caller commits)."""
    content = read_roadmap(library_dir)
    # Two backend replicas starting together must not load at the same time.
    db.execute(text("SELECT pg_advisory_xact_lock(:key)"), {"key": SEED_LOCK_KEY})
    created = kept = written = 0
    positions = []
    for topic in content.topics():
        for code in topic.problems:
            folder = library_dir / "problems" / code
            problem = db.scalar(select(Problem).where(Problem.code == code))
            is_new = problem is None
            if problem is None:
                problem = _create_problem(db, folder)
                created += 1
            else:
                kept += 1
            written += _write_tests(db, folder, problem, problems_dir, is_new=is_new)
            positions.append({"b_problem": problem.id, "b_position": len(positions) + 1})

    # The practice list follows the roadmap, so it starts with the easy problems.
    links = ContestProblem.__table__
    db.connection().execute(
        update(links)
        .where(links.c.contest_id == practice_contest_id(db))
        .where(links.c.problem_id == bindparam("b_problem"))
        .values(order_index=bindparam("b_position")),
        positions,
    )
    db.expire_all()

    roadmap = db.get(Roadmap, ROADMAP_CODE)
    if roadmap is None:
        db.add(Roadmap(code=ROADMAP_CODE, content=content.model_dump()))
    else:
        roadmap.content = content.model_dump()
    db.flush()
    return LibrarySummary(created, kept, written, len(content.topics()))


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    settings = get_settings()
    with SessionLocal() as db:
        summary = run_load_library(db, Path(settings.library_dir), Path(settings.problems_dir))
        db.commit()
    logger.info("Library loaded: %s", summary)


if __name__ == "__main__":
    main()
