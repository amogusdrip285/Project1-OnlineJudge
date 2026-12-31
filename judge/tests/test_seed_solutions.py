"""Reference solutions must get AC (and wa.* must not), WEEK2_PLAN §3.5: the seed problems in
data/seed/problems (tests in a folder) and the library in data/library/problems (tests.zip).

Needs Linux + g++. The folders are found in $SEED_PROBLEMS_DIR and $LIBRARY_PROBLEMS_DIR, else in
/data or ../data. In the judge image, mount them:
docker run --rm -v "$PWD/data/seed:/data/seed:ro" \\
    -v "$PWD/data/library:/data/library:ro" oj-judge-test
"""

import os
import shutil
import zipfile
from pathlib import Path

import pytest
import yaml

pytest.importorskip("resource")
if shutil.which("g++") is None or shutil.which("python3") is None:
    pytest.skip("g++ / python3 not installed", allow_module_level=True)

from judge.config import JudgeSettings  # noqa: E402
from judge.engine import CaseFiles, judge_source  # noqa: E402
from judge.languages import load_languages  # noqa: E402


def _problem_dirs(collection: str) -> list[Path]:
    candidates = [
        os.environ.get(f"{collection.upper()}_PROBLEMS_DIR"),
        f"/data/{collection}/problems",
        str(Path(__file__).resolve().parents[2] / "data" / collection / "problems"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_dir():
            return sorted(p for p in Path(candidate).iterdir() if p.is_dir())
    return []


PROBLEM_DIRS = _problem_dirs("seed") + _problem_dirs("library")
if not PROBLEM_DIRS:
    pytest.skip("no problems folder found", allow_module_level=True)

LANGS = load_languages()
LANG_BY_EXT = {".cpp": "cpp17", ".py": "python3"}


def _solutions():
    for problem_dir in PROBLEM_DIRS:
        for solution in sorted((problem_dir / "solutions").glob("*")):
            # brute.py is right but slow: only data/library/generate.py uses it, on small tests.
            if solution.suffix in LANG_BY_EXT and solution.stem in ("ac", "wa"):
                yield pytest.param(problem_dir, solution, id=f"{problem_dir.name}/{solution.name}")


def _cases(problem_dir: Path, unpack_to: Path) -> list[CaseFiles]:
    tests = problem_dir / "tests"
    if (problem_dir / "tests.zip").is_file():
        tests = unpack_to
        with zipfile.ZipFile(problem_dir / "tests.zip") as archive:
            archive.extractall(tests)
    inputs = sorted(tests.glob("*.in"), key=lambda p: int(p.stem))
    return [CaseFiles(i, p, p.with_suffix(".out")) for i, p in enumerate(inputs, start=1)]


@pytest.mark.parametrize(("problem_dir", "solution"), list(_solutions()))
def test_reference_solution(problem_dir: Path, solution: Path, tmp_path: Path):
    meta = yaml.safe_load((problem_dir / "problem.yaml").read_text(encoding="utf-8"))
    cases = _cases(problem_dir, tmp_path)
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
        slowest = max(o.time_ms or 0 for o in outcomes)
        print(f"SLOWEST {slowest / meta['time_limit_ms']:.2f} {problem_dir.name}/{solution.name}")
    else:
        assert verdict.status != "AC"
