"""Every verdict must be produced by its sample program (needs Linux + toolchains).

Run as root (the judge image) to also exercise the uid drop in judge/sandbox.py:
    docker build --target test -t oj-judge-test judge && docker run --rm oj-judge-test
"""

import shutil
import time
from pathlib import Path

import pytest

pytest.importorskip("resource")

from judge.config import JudgeSettings  # noqa: E402
from judge.engine import CaseFiles, judge_source, run_custom_input  # noqa: E402
from judge.languages import load_languages  # noqa: E402
from judge.verdict import MAX_RUN_STDERR_BYTES, MAX_RUN_STDOUT_BYTES  # noqa: E402

SAMPLES = Path(__file__).resolve().parent.parent / "samples"
LANGS = load_languages()
SETTINGS = JudgeSettings()
EXT = {"cpp17": "cpp", "python3": "py", "c11": "c", "java17": "java"}
TOOL_FOR = {
    "cpp17": ("g++",),
    "python3": ("python3",),
    "c11": ("gcc",),
    "java17": ("javac", "java"),
}

# A+B problem: (input, expected output)
TESTS = [("3 5\n", "8\n"), ("-5 2\n", "-3\n"), ("10 20\n", "30\n"), ("0 0\n", "0\n")]


def _require_lang(lang: str) -> None:
    missing = [tool for tool in TOOL_FOR[lang] if shutil.which(tool) is None]
    if missing:
        pytest.skip(f"{lang} toolchain missing: {', '.join(missing)}")


@pytest.fixture
def cases(tmp_path):
    result = []
    for i, (inp, out) in enumerate(TESTS, start=1):
        (tmp_path / f"{i}.in").write_text(inp)
        (tmp_path / f"{i}.out").write_text(out)
        result.append(CaseFiles(i, tmp_path / f"{i}.in", tmp_path / f"{i}.out"))
    return result


def run(lang, name, cases, time_limit_ms=1000, memory_limit_mb=256):
    _require_lang(lang)
    return judge_source(
        settings=SETTINGS,
        language=LANGS[lang],
        source_code=(SAMPLES / lang / f"{name}.{EXT[lang]}").read_text(encoding="utf-8"),
        cases=cases,
        time_limit_ms=time_limit_ms,
        memory_limit_mb=memory_limit_mb,
        max_points=100,
    )


@pytest.mark.parametrize("lang", ["cpp17", "python3", "c11", "java17"])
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


@pytest.mark.parametrize("lang", ["cpp17", "python3", "c11", "java17"])
def test_compile_error(lang, cases):
    verdict, outcomes = run(lang, "ce", cases)
    assert verdict.status == "CE" and verdict.score == 0
    assert verdict.compile_output and outcomes == []


def test_python_compile_output_shows_syntax_error(cases):
    verdict, _ = run("python3", "ce", cases)
    assert verdict.compile_output is not None and "SyntaxError" in verdict.compile_output


def test_tle_time_is_capped_at_limit(cases):
    verdict, outcomes = run("cpp17", "tle", cases, time_limit_ms=500)
    assert verdict.status == "TLE"
    assert all(o.verdict == "TLE" and o.time_ms >= 500 for o in outcomes)


def test_java_tle_uses_double_time_limit(cases):
    """FEATURES §4 F4 / §5: Java TLE uses time_multiplier = 2.0."""
    verdict, outcomes = run("java17", "tle", cases[:1], time_limit_ms=500)
    assert verdict.status == "TLE"
    assert outcomes[0].verdict == "TLE"
    assert outcomes[0].time_ms >= 1000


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


def test_output_limit_gives_wa(cases):
    _require_lang("python3")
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


# --- F2: Run with custom input ---


@pytest.mark.parametrize("lang", ["cpp17", "python3", "c11", "java17"])
def test_custom_run_ok(lang):
    _require_lang(lang)
    source = (SAMPLES / lang / f"ac.{EXT[lang]}").read_text(encoding="utf-8")
    out = run_custom_input(
        settings=SETTINGS,
        language=LANGS[lang],
        source_code=source,
        input_text="17 25\n",
        time_limit_ms=1000,
        memory_limit_mb=256,
    )
    assert (out.status, out.verdict) == ("DONE", "OK")
    assert out.stdout == "42\n"
    assert out.stderr == ""
    assert out.compile_output is None
    assert out.time_ms is not None and out.memory_kb is not None


@pytest.mark.parametrize("lang", ["cpp17", "python3", "c11", "java17"])
def test_custom_run_ce(lang):
    _require_lang(lang)
    source = (SAMPLES / lang / f"ce.{EXT[lang]}").read_text(encoding="utf-8")
    out = run_custom_input(
        settings=SETTINGS,
        language=LANGS[lang],
        source_code=source,
        input_text="1 2\n",
        time_limit_ms=1000,
        memory_limit_mb=256,
    )
    assert out.status == "CE"
    assert out.verdict is None
    assert out.compile_output


@pytest.mark.parametrize(
    ("name", "expected_verdict"),
    [("tle", "TLE"), ("mle", "MLE"), ("re", "RE")],
)
def test_custom_run_error_verdicts(name, expected_verdict):
    _require_lang("cpp17")
    source = (SAMPLES / "cpp17" / f"{name}.cpp").read_text(encoding="utf-8")
    out = run_custom_input(
        settings=SETTINGS,
        language=LANGS["cpp17"],
        source_code=source,
        input_text="",
        time_limit_ms=500,
        memory_limit_mb=256,
    )
    assert (out.status, out.verdict) == ("DONE", expected_verdict)


def test_custom_run_captures_and_truncates_stdout_and_stderr():
    _require_lang("python3")
    source = (
        "import sys\n"
        "sys.stderr.write('E' * 20000)\n"
        "sys.stderr.flush()\n"
        "sys.stdout.write('A\\x00' + 'O' * 80000)\n"
    )
    out = run_custom_input(
        settings=SETTINGS,
        language=LANGS["python3"],
        source_code=source,
        input_text="",
        time_limit_ms=1000,
        memory_limit_mb=256,
    )
    assert (out.status, out.verdict) == ("DONE", "OK")
    assert out.stdout is not None and "\x00" not in out.stdout
    assert out.stderr is not None
    assert len(out.stdout.encode("utf-8")) <= MAX_RUN_STDOUT_BYTES
    assert len(out.stderr.encode("utf-8")) == MAX_RUN_STDERR_BYTES
