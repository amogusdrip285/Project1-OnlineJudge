"""Every verdict must be produced by its sample program (needs Linux + g++)."""

import shutil
import sys
import time
from pathlib import Path

import pytest

pytest.importorskip("resource")
if shutil.which("g++") is None:
    pytest.skip("g++ not installed", allow_module_level=True)

from judge.config import JudgeSettings  # noqa: E402
from judge.engine import CaseFiles, judge_source  # noqa: E402
from judge.languages import load_languages  # noqa: E402

SAMPLES = Path(__file__).resolve().parent.parent / "samples"
LANGS = load_languages()
SETTINGS = JudgeSettings()

# A+B problem: (input, expected output)
TESTS = [("3 5\n", "8\n"), ("-5 2\n", "-3\n"), ("10 20\n", "30\n"), ("0 0\n", "0\n")]


@pytest.fixture
def cases(tmp_path):
    result = []
    for i, (inp, out) in enumerate(TESTS, start=1):
        (tmp_path / f"{i}.in").write_text(inp)
        (tmp_path / f"{i}.out").write_text(out)
        result.append(CaseFiles(i, tmp_path / f"{i}.in", tmp_path / f"{i}.out"))
    return result


def run(sample, lang, cases, time_limit_ms=1000, memory_limit_mb=256):
    return judge_source(
        settings=SETTINGS,
        language=LANGS[lang],
        source_code=(SAMPLES / sample).read_text(),
        cases=cases,
        time_limit_ms=time_limit_ms,
        memory_limit_mb=memory_limit_mb,
        max_points=100,
    )


@pytest.mark.parametrize(
    ("sample", "lang", "status", "score"),
    [
        ("ac.cpp", "cpp17", "AC", 100),
        ("ac.py", "python3", "AC", 100),
        ("wa.cpp", "cpp17", "WA", 0),
        ("re.cpp", "cpp17", "RE", 0),
        ("tle.cpp", "cpp17", "TLE", 0),
        ("mle.cpp", "cpp17", "MLE", 0),
        ("partial.cpp", "cpp17", "PARTIAL", 75),
        ("sleep.py", "python3", "TLE", 0),
    ],
)
def test_verdicts(sample, lang, status, score, cases):
    verdict, outcomes = run(sample, lang, cases)
    assert verdict.status == status
    assert verdict.score == score
    assert len(outcomes) == len(TESTS)  # every test always runs


def test_compile_error(cases):
    verdict, outcomes = run("ce.cpp", "cpp17", cases)
    assert verdict.status == "CE" and verdict.compile_output and outcomes == []


def test_no_testcases_is_se():
    verdict, _ = run("ac.cpp", "cpp17", [])
    assert verdict.status == "SE"


def test_fork_bomb_does_not_hang(cases):
    start = time.monotonic()
    verdict, _ = run("forkbomb.py", "python3", cases)
    assert time.monotonic() - start < 30
    assert verdict.status in {"RE", "TLE", "MLE"}
