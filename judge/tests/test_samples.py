"""Every verdict must be produced by its sample program (needs Linux + g++ + python3).

Run as root (the judge image) to also exercise the uid drop in judge/sandbox.py:
    docker build --target test -t oj-judge-test judge && docker run --rm oj-judge-test
"""

import shutil
import time
from pathlib import Path

import pytest

pytest.importorskip("resource")
if shutil.which("g++") is None or shutil.which("python3") is None:
    pytest.skip("g++ / python3 not installed", allow_module_level=True)

from judge.config import JudgeSettings  # noqa: E402
from judge.engine import CaseFiles, judge_source  # noqa: E402
from judge.languages import load_languages  # noqa: E402

SAMPLES = Path(__file__).resolve().parent.parent / "samples"
LANGS = load_languages()
SETTINGS = JudgeSettings()
EXT = {"cpp17": "cpp", "python3": "py"}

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


def run(lang, name, cases, time_limit_ms=1000, memory_limit_mb=256):
    return judge_source(
        settings=SETTINGS,
        language=LANGS[lang],
        source_code=(SAMPLES / lang / f"{name}.{EXT[lang]}").read_text(),
        cases=cases,
        time_limit_ms=time_limit_ms,
        memory_limit_mb=memory_limit_mb,
        max_points=100,
    )


@pytest.mark.parametrize("lang", ["cpp17", "python3"])
@pytest.mark.parametrize(
    ("name", "status", "score"),
    [
        ("ac", "AC", 100),
        ("wa", "WA", 0),
        ("re", "RE", 0),
        ("tle", "TLE", 0),
        ("mle", "MLE", 0),
        ("partial", "PARTIAL", 75),
    ],
)
def test_verdicts(lang, name, status, score, cases):
    verdict, outcomes = run(lang, name, cases)
    assert (verdict.status, verdict.score) == (status, score), outcomes
    assert len(outcomes) == len(TESTS)  # every test always runs
    assert verdict.tests_total == len(TESTS)
    assert verdict.time_ms is not None and verdict.memory_kb is not None


@pytest.mark.parametrize("lang", ["cpp17", "python3"])
def test_compile_error(lang, cases):
    verdict, outcomes = run(lang, "ce", cases)
    assert verdict.status == "CE" and verdict.score == 0
    assert verdict.compile_output and outcomes == []


def test_python_compile_output_shows_syntax_error(cases):
    verdict, _ = run("python3", "ce", cases)
    assert "SyntaxError" in verdict.compile_output


def test_tle_time_is_capped_at_limit(cases):
    verdict, outcomes = run("cpp17", "tle", cases, time_limit_ms=500)
    assert all(o.verdict == "TLE" and o.time_ms >= 500 for o in outcomes)


def test_sleeping_program_is_tle(cases):
    start = time.monotonic()
    verdict, _ = run("python3", "sleep", cases)
    assert verdict.status == "TLE"
    assert time.monotonic() - start < 4 * len(TESTS)  # killed by the wall-clock timer


def test_no_testcases_is_se():
    verdict, _ = run("cpp17", "ac", [])
    assert verdict.status == "SE"


def test_fork_bomb_does_not_hang(cases):
    start = time.monotonic()
    verdict, _ = run("python3", "forkbomb", cases)
    assert time.monotonic() - start < 30
    assert verdict.status in {"RE", "TLE", "MLE"}


def test_output_limit_gives_wa(tmp_path, cases):
    settings = JudgeSettings(max_output_bytes=1024)
    verdict, outcomes = judge_source(
        settings=settings,
        language=LANGS["python3"],
        source_code="import sys\nsys.stdout.write('x' * 100000)\n",
        cases=cases,
        time_limit_ms=1000,
        memory_limit_mb=256,
        max_points=100,
    )
    assert verdict.status == "WA"
    assert all(o.verdict == "WA" for o in outcomes)
