"""F9 custom checkers (testlib.h compatible): compile with cache and run inside the sandbox."""

import contextlib
import os
import shutil
import tempfile
import uuid
from pathlib import Path

from judge.sandbox import SANDBOX_UID, compile_source, prepare_workdir, run_program, write_source

CHECKER_CACHE_DIR = Path(tempfile.gettempdir()) / "judge-checkers"
CHECKER_TIME_LIMIT_MS = 10_000
CHECKER_MEMORY_LIMIT_MB = 512
CHECKER_MAX_OUTPUT_BYTES = 1024 * 1024
CHECKER_COMPILE_CMD = (
    "g++",
    "-O2",
    "-std=c++17",
    "-pipe",
    "-I/usr/local/include",
    "-o",
    "checker",
    "checker.cpp",
)


class CheckerError(Exception):
    """Custom checker is missing, failed to compile, crashed, or returned an invalid exit code."""


def _is_root() -> bool:
    return os.geteuid() == 0


def _make_readable_by_sandbox(path: Path) -> None:
    os.chmod(path, 0o400)
    if _is_root():
        os.chown(path, SANDBOX_UID, SANDBOX_UID)


def ensure_checker_binary(
    problem_id: int,
    source_path: Path,
    *,
    compile_timeout_seconds: int = 10,
    cache_dir: Path | None = None,
) -> Path:
    """Compile `<problem_id>/checker.cpp` on first use and cache by `(problem_id, mtime_ns)`."""
    if not source_path.is_file():
        raise CheckerError(f"custom checker file missing for problem {problem_id}: {source_path}")

    mtime_ns = source_path.stat().st_mtime_ns
    cache = cache_dir or CHECKER_CACHE_DIR
    cache.mkdir(parents=True, exist_ok=True)
    os.chmod(cache, 0o755)

    binary_path = cache / f"checker_{problem_id}_{mtime_ns}"
    if binary_path.is_file():
        return binary_path

    source_text = source_path.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="judge-checker-build-") as tmp:
        build_dir = Path(tmp)
        prepare_workdir(build_dir)
        write_source(build_dir, "checker.cpp", source_text)
        ok, output = compile_source(CHECKER_COMPILE_CMD, build_dir, compile_timeout_seconds)
        if not ok:
            raise CheckerError(
                f"custom checker compilation failed for problem {problem_id}: {output[:500]}"
            )
        built = build_dir / "checker"
        if not built.is_file():
            raise CheckerError(f"custom checker binary not produced for problem {problem_id}")

        staged = cache / f".checker_{problem_id}_{mtime_ns}_{uuid.uuid4().hex}"
        try:
            shutil.copyfile(built, staged)
            os.chmod(staged, 0o755)
            os.replace(staged, binary_path)
        finally:
            staged.unlink(missing_ok=True)

    # Prune older cached versions for this problem so /tmp doesn't grow unbounded.
    for old in cache.glob(f"checker_{problem_id}_*"):
        if old.name != binary_path.name:
            with contextlib.suppress(OSError):
                old.unlink()

    return binary_path


def run_custom_checker(
    binary_path: Path,
    *,
    input_path: Path,
    actual_output: str,
    expected_path: Path,
) -> str:
    """Run `./checker <input> <user_output> <expected_output>` inside the sandbox.

    Exit code 0 -> AC, 1 -> WA, 2 -> WA (presentation error), anything else -> CheckerError (SE).
    """
    with tempfile.TemporaryDirectory(prefix="judge-checker-run-") as tmp:
        run_dir = Path(tmp)
        prepare_workdir(run_dir)
        in_copy = run_dir / "input.txt"
        out_copy = run_dir / "output.txt"
        ans_copy = run_dir / "answer.txt"
        stdin_empty = run_dir / "stdin.txt"

        shutil.copyfile(input_path, in_copy)
        out_copy.write_text(actual_output, encoding="utf-8")
        shutil.copyfile(expected_path, ans_copy)
        stdin_empty.write_bytes(b"")

        for path in (in_copy, out_copy, ans_copy):
            _make_readable_by_sandbox(path)

        result = run_program(
            (str(binary_path), str(in_copy), str(out_copy), str(ans_copy)),
            run_dir,
            stdin_empty,
            time_limit_ms=CHECKER_TIME_LIMIT_MS,
            memory_limit_mb=CHECKER_MEMORY_LIMIT_MB,
            max_output_bytes=CHECKER_MAX_OUTPUT_BYTES,
        )

    if result.timed_out:
        raise CheckerError("custom checker timed out")
    if result.memory_exceeded:
        raise CheckerError("custom checker exceeded memory limit")
    if result.signal_num is not None:
        raise CheckerError(f"custom checker terminated by signal {result.signal_num}")
    if result.exit_code == 0:
        return "AC"
    if result.exit_code in (1, 2):
        return "WA"
    raise CheckerError(f"custom checker exited with code {result.exit_code}: {result.stderr[:300]}")
