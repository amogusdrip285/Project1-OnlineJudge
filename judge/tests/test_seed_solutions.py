"""Reference solutions of the seed problems must get AC (and wa.* must not), WEEK2_PLAN §3.5.

Needs Linux + g++. The seed folder is found at $SEED_PROBLEMS_DIR, else ../data/seed/problems.
In the judge image, mount it: docker run --rm -v "$PWD/data/seed:/data/seed:ro" oj-judge-test
"""

import os
import shutil
from pathlib import Path

import pytest
import yaml

pytest.importorskip("resource")
if shutil.which("g++") is None or shutil.which("python3") is None:
    pytest.skip("g++ / python3 not installed", allow_module_level=True)

from judge.config import JudgeSettings  # noqa: E402
from judge.engine import CaseFiles, judge_source  # noqa: E402
from judge.languages import load_languages  # noqa: E402


def _seed_dir() -> Path | None:
    candidates = [
        os.environ.get("SEED_PROBLEMS_DIR"),
        "/data/seed/problems",
        str(Path(__file__).resolve().parents[2] / "data" / "seed" / "problems"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_dir():
            return Path(candidate)
    return None


SEED_DIR = _seed_dir()
if SEED_DIR is None:
    pytest.skip("seed problems folder not found", allow_module_level=True)

LANGS = load_languages()
LANG_BY_EXT = {".cpp": "cpp17", ".py": "python3"}


def _solutions():
    for problem_dir in sorted(p for p in SEED_DIR.iterdir() if p.is_dir()):
        for solution in sorted((problem_dir / "solutions").glob("*")):
            if solution.suffix in LANG_BY_EXT:
                yield pytest.param(problem_dir, solution, id=f"{problem_dir.name}/{solution.name}")


def _cases(problem_dir: Path) -> list[CaseFiles]:
    tests = problem_dir / "tests"
    inputs = sorted(tests.glob("*.in"), key=lambda p: int(p.stem))
    return [CaseFiles(i, p, p.with_suffix(".out")) for i, p in enumerate(inputs, start=1)]


@pytest.mark.parametrize(("problem_dir", "solution"), list(_solutions()))
def test_seed_solution(problem_dir: Path, solution: Path):
    meta = yaml.safe_load((problem_dir / "problem.yaml").read_text(encoding="utf-8"))
    cases = _cases(problem_dir)
    assert cases, "problem has no tests"
    verdict, outcomes = judge_source(
        settings=JudgeSettings(),
        language=LANGS[LANG_BY_EXT[solution.suffix]],
        source_code=solution.read_text(encoding="utf-8"),
        cases=cases,
        time_limit_ms=meta.get("time_limit_ms", 1000),
        memory_limit_mb=meta.get("memory_limit_mb", 256),
        max_points=meta.get("max_points", 100),
    )
    if solution.stem == "ac":
        assert verdict.status == "AC", [(o.testcase_id, o.verdict, o.time_ms) for o in outcomes]
        assert verdict.score == meta.get("max_points", 100)
    else:
        assert verdict.status != "AC"
