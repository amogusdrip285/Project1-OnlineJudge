"""Judge one source file against testcases or a single custom input. No database access here."""

import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from judge.config import JudgeSettings
from judge.languages import LanguageConfig
from judge.sandbox import compile_source, prepare_workdir, run_program, write_source
from judge.verdict import (
    MAX_RUN_STDERR_BYTES,
    MAX_RUN_STDOUT_BYTES,
    SubmissionVerdict,
    TestOutcome,
    TestRunOutcome,
    aggregate_submission,
    decide_run_verdict,
    decide_test_verdict,
    make_run_outcome,
)


@dataclass(frozen=True)
class CaseFiles:
    testcase_id: int
    input_path: Path
    output_path: Path


def judge_source(
    *,
    settings: JudgeSettings,
    language: LanguageConfig,
    source_code: str,
    cases: Sequence[CaseFiles],  # must be sorted by order_index
    time_limit_ms: int,
    memory_limit_mb: int,
    max_points: int,
) -> tuple[SubmissionVerdict, list[TestOutcome]]:
    """Compile (if needed) and run every testcase (no early stop: scores are partial)."""
    if not cases:
        return aggregate_submission(max_points=max_points, outcomes=[]), []  # -> SE

    effective_time_ms = language.effective_time_limit_ms(time_limit_ms)
    run_cmd = language.run_command(memory_limit_mb)
    use_rlimit_as = not language.memory_by_jvm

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
            expected = case.output_path.read_text(encoding="utf-8", errors="replace")
            verdict_code = decide_test_verdict(
                timed_out=result.timed_out,
                memory_exceeded=result.memory_exceeded,
                exit_code=result.exit_code,
                signal_num=result.signal_num,
                actual_output=result.stdout,
                expected_output=expected,
                output_truncated=result.output_truncated,
            )
            outcomes.append(
                TestOutcome(case.testcase_id, verdict_code, result.time_ms, result.memory_kb)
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
