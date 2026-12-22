"""Per-test verdict, submission score aggregation, and custom test-run outcomes."""

from collections.abc import Sequence
from dataclasses import dataclass

from judge.compare import outputs_match, outputs_match_float

TEST_VERDICTS = ("AC", "WA", "TLE", "MLE", "RE")
FINAL_STATUSES = ("AC", "WA", "TLE", "MLE", "RE", "CE", "PARTIAL", "SE")
RUN_STATUSES = ("DONE", "CE", "SE")
RUN_VERDICTS = ("OK", "TLE", "MLE", "RE")
CHECKER_TYPES = ("exact", "float", "custom")

MAX_COMPILE_OUTPUT_BYTES = 10 * 1024
MAX_RUN_STDOUT_BYTES = 64 * 1024
MAX_RUN_STDERR_BYTES = 8 * 1024
MAX_SAMPLE_PREVIEW_BYTES = 4 * 1024


@dataclass(frozen=True)
class TestOutcome:
    """Result for a single testcase execution."""

    __test__ = False  # name starts with "Test" but this is not a pytest class

    testcase_id: int
    verdict: str
    time_ms: int
    memory_kb: int
    output_preview: str | None = None  # F10: sample tests only, cut to 4 KB


@dataclass(frozen=True)
class SubmissionVerdict:
    """Aggregated submission verdict and metrics ready to persist to DB."""

    status: str
    score: int
    tests_passed: int
    tests_total: int
    time_ms: int | None
    memory_kb: int | None
    compile_output: str | None


@dataclass(frozen=True)
class TestRunOutcome:
    """Result of a single F2 custom-input run ready to persist to `test_runs`."""

    __test__ = False  # name starts with "Test" but this is not a pytest class

    status: str
    verdict: str | None
    stdout: str | None
    stderr: str | None
    compile_output: str | None
    time_ms: int | None
    memory_kb: int | None


def truncate_text(text: str | None, max_bytes: int) -> str | None:
    """Strip NUL bytes (PostgreSQL TEXT rejects them) and cap at max_bytes UTF-8 bytes."""
    if text is None:
        return None
    cleaned = text.replace("\x00", "")
    encoded = cleaned.encode("utf-8")
    if len(encoded) <= max_bytes:
        return cleaned
    return encoded[:max_bytes].decode("utf-8", errors="ignore")


def truncate_compile_output(
    stderr: str | None, max_bytes: int = MAX_COMPILE_OUTPUT_BYTES
) -> str | None:
    """Cap compiler stderr at max_bytes UTF-8 bytes without splitting multibyte chars."""
    return truncate_text(stderr, max_bytes)


def decide_test_verdict(
    *,
    timed_out: bool,
    memory_exceeded: bool,
    exit_code: int | None,
    signal_num: int | None,
    actual_output: str,
    expected_output: str,
    output_truncated: bool = False,
    checker_type: str = "exact",
    float_epsilon: float = 1e-6,
) -> str:
    """Determine single-test verdict in priority order: TLE -> MLE -> RE -> AC/WA."""
    if timed_out:
        return "TLE"
    if memory_exceeded:
        return "MLE"
    if signal_num is not None or (exit_code is not None and exit_code != 0):
        return "RE"
    if output_truncated:
        return "WA"
    if checker_type == "float":
        return "AC" if outputs_match_float(actual_output, expected_output, float_epsilon) else "WA"
    if checker_type == "exact":
        return "AC" if outputs_match(actual_output, expected_output) else "WA"
    raise ValueError(f"Unsupported built-in checker_type: {checker_type!r}")


def decide_run_verdict(
    *,
    timed_out: bool,
    memory_exceeded: bool,
    exit_code: int | None,
    signal_num: int | None,
) -> str:
    """Determine F2 test-run verdict in priority order: TLE -> MLE -> RE -> OK."""
    if timed_out:
        return "TLE"
    if memory_exceeded:
        return "MLE"
    if signal_num is not None or (exit_code is not None and exit_code != 0):
        return "RE"
    return "OK"


def make_run_outcome(
    *,
    verdict: str | None = None,
    stdout: str = "",
    stderr: str = "",
    time_ms: int | None = None,
    memory_kb: int | None = None,
    compile_failed: bool = False,
    compile_output: str | None = None,
    system_error: bool = False,
) -> TestRunOutcome:
    """Build a DB-ready TestRunOutcome with stdout (64 KB), stderr (8 KB), compile (10 KB) caps."""
    if system_error:
        return TestRunOutcome(
            status="SE",
            verdict=None,
            stdout=None,
            stderr=None,
            compile_output=None,
            time_ms=None,
            memory_kb=None,
        )
    if compile_failed:
        return TestRunOutcome(
            status="CE",
            verdict=None,
            stdout=None,
            stderr=None,
            compile_output=truncate_compile_output(compile_output),
            time_ms=None,
            memory_kb=None,
        )
    if verdict not in RUN_VERDICTS:
        raise ValueError(f"Invalid test-run verdict: {verdict!r}")
    return TestRunOutcome(
        status="DONE",
        verdict=verdict,
        stdout=truncate_text(stdout, MAX_RUN_STDOUT_BYTES),
        stderr=truncate_text(stderr, MAX_RUN_STDERR_BYTES),
        compile_output=None,
        time_ms=time_ms,
        memory_kb=memory_kb,
    )


def aggregate_submission(
    *,
    max_points: int,
    outcomes: Sequence[TestOutcome],
    compile_failed: bool = False,
    compile_output: str | None = None,
    system_error: bool = False,
) -> SubmissionVerdict:
    """Compute final submission status, partial score, and max time/memory."""
    if system_error:
        return SubmissionVerdict(
            status="SE",
            score=0,
            tests_passed=0,
            tests_total=len(outcomes),
            time_ms=None,
            memory_kb=None,
            compile_output=None,
        )

    if compile_failed:
        return SubmissionVerdict(
            status="CE",
            score=0,
            tests_passed=0,
            tests_total=0,
            time_ms=None,
            memory_kb=None,
            compile_output=truncate_compile_output(compile_output),
        )

    tests_total = len(outcomes)
    if tests_total == 0:
        return SubmissionVerdict(
            status="SE",
            score=0,
            tests_passed=0,
            tests_total=0,
            time_ms=None,
            memory_kb=None,
            compile_output=None,
        )

    for outcome in outcomes:
        if outcome.verdict not in TEST_VERDICTS:
            raise ValueError(f"Invalid testcase verdict: {outcome.verdict}")

    tests_passed = sum(1 for outcome in outcomes if outcome.verdict == "AC")
    score = (max_points * tests_passed) // tests_total
    max_time_ms = max(outcome.time_ms for outcome in outcomes)
    max_memory_kb = max(outcome.memory_kb for outcome in outcomes)

    if tests_passed == tests_total:
        status = "AC"
    elif tests_passed >= 1:
        status = "PARTIAL"
    else:
        status = outcomes[0].verdict

    return SubmissionVerdict(
        status=status,
        score=score,
        tests_passed=tests_passed,
        tests_total=tests_total,
        time_ms=max_time_ms,
        memory_kb=max_memory_kb,
        compile_output=None,
    )
