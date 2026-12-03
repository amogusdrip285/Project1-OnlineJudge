"""Judge one source file against a list of testcases. No database access here."""

import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from judge.config import JudgeSettings
from judge.languages import LanguageConfig
from judge.sandbox import compile_source, prepare_workdir, run_program, write_source
from judge.verdict import (
    SubmissionVerdict,
    TestOutcome,
    aggregate_submission,
    decide_test_verdict,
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

    with tempfile.TemporaryDirectory(prefix="judge-") as tmp:
        workdir = Path(tmp)
        prepare_workdir(workdir)
        write_source(workdir, language.source_file, source_code)

        if language.compile:
            ok, output = compile_source(
                language.compile, workdir, settings.compile_timeout_seconds
            )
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
                language.run,
                workdir,
                case.input_path,
                time_limit_ms=time_limit_ms,
                memory_limit_mb=memory_limit_mb,
                max_output_bytes=settings.max_output_bytes,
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
