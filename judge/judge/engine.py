"""Judge one source file against testcases or a single custom input. No database access here."""

import logging
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from judge.checker import CheckerError, ensure_checker_binary, run_custom_checker
from judge.config import JudgeSettings
from judge.languages import LanguageConfig
from judge.sandbox import compile_source, prepare_workdir, run_program, write_source
from judge.verdict import (
    MAX_RUN_STDERR_BYTES,
    MAX_RUN_STDOUT_BYTES,
    MAX_SAMPLE_PREVIEW_BYTES,
    SubmissionVerdict,
    TestOutcome,
    TestRunOutcome,
    aggregate_submission,
    decide_run_verdict,
    decide_test_verdict,
    make_run_outcome,
    truncate_text,
)

log = logging.getLogger("judge.engine")


@dataclass(frozen=True)
class CaseFiles:
    testcase_id: int
    input_path: Path
    output_path: Path
    is_sample: bool = False


def judge_source(
    *,
    settings: JudgeSettings,
    language: LanguageConfig,
    source_code: str,
    cases: Sequence[CaseFiles],  # must be sorted by order_index
    time_limit_ms: int,
    memory_limit_mb: int,
    max_points: int,
    checker_type: str = "exact",
    float_epsilon: float = 1e-6,
    problem_id: int = 0,
    checker_path: Path | None = None,
    checker_cache_dir: Path | None = None,
) -> tuple[SubmissionVerdict, list[TestOutcome]]:
    """Compile (if needed) and run every testcase (no early stop: scores are partial)."""
    if not cases:
        return aggregate_submission(max_points=max_points, outcomes=[]), []  # -> SE

    effective_time_ms = language.effective_time_limit_ms(time_limit_ms)
    run_cmd = language.run_command(memory_limit_mb)
    use_rlimit_as = not language.memory_by_jvm

    checker_binary: Path | None = None
    if checker_type == "custom":
        try:
            if checker_path is None:
                raise CheckerError("custom checker path not provided")
            checker_binary = ensure_checker_binary(
                problem_id,
                checker_path,
                compile_timeout_seconds=settings.compile_timeout_seconds,
                cache_dir=checker_cache_dir,
            )
        except CheckerError:
            log.exception("problem %s: custom checker preparation failed", problem_id)
            return (
                aggregate_submission(max_points=max_points, outcomes=[], system_error=True),
                [],
            )

    with tempfile.TemporaryDirectory(prefix="judge-") as tmp:
        workdir = Path(tmp)
        prepare_workdir(workdir)
        write_source(workdir, language.source_file, source_code)

        if language.compile:
            ok, output = compile_source(language.compile, workdir, settings.compile_timeout_seconds)
            if not ok:
                verdict = aggregate_submission(
                    max_points=max_points,
                    outcomes=[],
                    compile_failed=True,
                    compile_output=output,
                )
                return verdict, []

        outcomes: list[TestOutcome] = []
        for case in cases:
            result = run_program(
                run_cmd,
                workdir,
                case.input_path,
                time_limit_ms=effective_time_ms,
                memory_limit_mb=memory_limit_mb,
                max_output_bytes=settings.max_output_bytes,
                use_rlimit_as=use_rlimit_as,
            )
            # F10: store first 4 KB of user stdout only for sample tests; hidden tests stay None.
            preview = (
                truncate_text(result.stdout, MAX_SAMPLE_PREVIEW_BYTES) if case.is_sample else None
            )

            if result.timed_out:
                verdict_code = "TLE"
            elif result.memory_exceeded:
                verdict_code = "MLE"
            elif result.signal_num is not None or (
                result.exit_code is not None and result.exit_code != 0
            ):
                verdict_code = "RE"
            elif result.output_truncated:
                verdict_code = "WA"
            elif checker_type == "custom":
                assert checker_binary is not None
                try:
                    verdict_code = run_custom_checker(
                        checker_binary,
                        input_path=case.input_path,
                        actual_output=result.stdout,
                        expected_path=case.output_path,
                    )
                except CheckerError:
                    log.exception(
                        "problem %s testcase %s: custom checker failed",
                        problem_id,
                        case.testcase_id,
                    )
                    return (
                        aggregate_submission(max_points=max_points, outcomes=[], system_error=True),
                        [],
                    )
            else:
                expected = case.output_path.read_text(encoding="utf-8", errors="replace")
                verdict_code = decide_test_verdict(
                    timed_out=False,
                    memory_exceeded=False,
                    exit_code=0,
                    signal_num=None,
                    actual_output=result.stdout,
                    expected_output=expected,
                    output_truncated=False,
                    checker_type=checker_type,
                    float_epsilon=float_epsilon,
                )

            outcomes.append(
                TestOutcome(
                    case.testcase_id,
                    verdict_code,
                    result.time_ms,
                    result.memory_kb,
                    preview,
                )
            )

    return aggregate_submission(max_points=max_points, outcomes=outcomes), outcomes


def run_custom_input(
    *,
    settings: JudgeSettings,
    language: LanguageConfig,
    source_code: str,
    input_text: str,
    time_limit_ms: int,
    memory_limit_mb: int,
) -> TestRunOutcome:
    """Compile (if needed) and run once on user-supplied stdin (FEATURES §4 F2)."""
    effective_time_ms = language.effective_time_limit_ms(time_limit_ms)
    run_cmd = language.run_command(memory_limit_mb)
    use_rlimit_as = not language.memory_by_jvm

    with tempfile.TemporaryDirectory(prefix="judge-run-") as tmp:
        workdir = Path(tmp)
        prepare_workdir(workdir)
        write_source(workdir, language.source_file, source_code)

        if language.compile:
            ok, output = compile_source(language.compile, workdir, settings.compile_timeout_seconds)
            if not ok:
                return make_run_outcome(compile_failed=True, compile_output=output)

        stdin_path = workdir / "stdin.txt"
        stdin_path.write_bytes(input_text.encode("utf-8"))
        result = run_program(
            run_cmd,
            workdir,
            stdin_path,
            time_limit_ms=effective_time_ms,
            memory_limit_mb=memory_limit_mb,
            max_output_bytes=min(settings.max_output_bytes, MAX_RUN_STDOUT_BYTES),
            use_rlimit_as=use_rlimit_as,
            max_stderr_bytes=MAX_RUN_STDERR_BYTES,
        )

    verdict = decide_run_verdict(
        timed_out=result.timed_out,
        memory_exceeded=result.memory_exceeded,
        exit_code=result.exit_code,
        signal_num=result.signal_num,
    )
    return make_run_outcome(
        verdict=verdict,
        stdout=result.stdout,
        stderr=result.stderr,
        time_ms=result.time_ms,
        memory_kb=result.memory_kb,
    )
