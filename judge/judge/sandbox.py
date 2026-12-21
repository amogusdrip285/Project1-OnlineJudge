"""Compile and run untrusted code with resource limits. Linux only.

Isolation layers (the container itself has no internet, see docker-compose `internal` network):
  * child runs in its own session/process group, killed as a group on timeout
  * environment is cleared (the child never sees DATABASE_URL etc.)
  * when the judge runs as root, the child drops to an unprivileged uid
  * rlimits: CPU, address space (unless managed by JVM), file size, process count, no core dumps
"""

import contextlib
import math
import os
import resource
import signal
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

SANDBOX_UID = 10002
MIB = 1024 * 1024
AS_SLACK_MB = 64  # address space needed by the runtime itself, on top of the problem limit
MAX_PROCESSES = 64
WALL_GRACE_SECONDS = 0.5  # wall-clock allowance beyond the CPU limit (catches sleeping programs)
STDERR_KEEP_BYTES = 8 * 1024
COMPILE_LOG_KEEP_BYTES = 64 * 1024
MEMORY_MARKERS = ("bad_alloc", "MemoryError", "Cannot allocate memory", "OutOfMemoryError")

BASE_ENV = {
    "PATH": "/usr/local/bin:/usr/bin:/bin",
    "LANG": "C.UTF-8",
    "PYTHONDONTWRITEBYTECODE": "1",
}


@dataclass(frozen=True)
class RunResult:
    timed_out: bool
    memory_exceeded: bool
    exit_code: int | None
    signal_num: int | None
    stdout: str
    output_truncated: bool
    time_ms: int
    memory_kb: int
    stderr: str = ""


def _is_root() -> bool:
    return os.geteuid() == 0


def prepare_workdir(workdir: Path) -> None:
    """Make the work directory usable by the sandbox user."""
    os.chmod(workdir, 0o700)
    if _is_root():
        os.chown(workdir, SANDBOX_UID, SANDBOX_UID)


def write_source(workdir: Path, filename: str, text: str) -> None:
    path = workdir / filename
    path.write_text(text, encoding="utf-8")
    if _is_root():
        os.chown(path, SANDBOX_UID, SANDBOX_UID)


def _env(workdir: Path) -> dict[str, str]:
    return {**BASE_ENV, "HOME": str(workdir), "TMPDIR": str(workdir)}


def _child_setup(*, cpu_s: int | None, as_bytes: int | None, fsize_bytes: int, nproc: int):
    def setup() -> None:
        os.setsid()
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_FSIZE, (fsize_bytes, fsize_bytes))
        resource.setrlimit(resource.RLIMIT_NPROC, (nproc, nproc))
        if cpu_s is not None:
            resource.setrlimit(resource.RLIMIT_CPU, (cpu_s, cpu_s + 1))
        if as_bytes is not None:
            resource.setrlimit(resource.RLIMIT_AS, (as_bytes, as_bytes))
        if _is_root():
            os.setgroups([])
            os.setgid(SANDBOX_UID)
            os.setuid(SANDBOX_UID)

    return setup


def _kill_group(pid: int) -> None:
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(pid, signal.SIGKILL)


def compile_source(command: tuple[str, ...], workdir: Path, timeout_s: int) -> tuple[bool, str]:
    """Run the compiler. Returns (success, combined stdout+stderr)."""
    log_path = workdir / "compile.log"
    with log_path.open("wb") as log:
        proc = subprocess.Popen(
            list(command),
            cwd=workdir,
            env=_env(workdir),
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
            preexec_fn=_child_setup(cpu_s=None, as_bytes=None, fsize_bytes=64 * MIB, nproc=128),
        )
        try:
            proc.wait(timeout=timeout_s)
            timed_out = False
        except subprocess.TimeoutExpired:
            timed_out = True
        finally:
            _kill_group(proc.pid)
            proc.wait()
    with log_path.open("rb") as f:
        text = f.read(COMPILE_LOG_KEEP_BYTES).decode("utf-8", errors="replace")
    if timed_out:
        return False, f"Compilation timed out after {timeout_s}s\n{text}"
    return proc.returncode == 0, text


def run_program(
    command: tuple[str, ...],
    workdir: Path,
    stdin_path: Path,
    *,
    time_limit_ms: int,
    memory_limit_mb: int,
    max_output_bytes: int,
    use_rlimit_as: bool = True,
    max_stderr_bytes: int = STDERR_KEEP_BYTES,
) -> RunResult:
    """Run one testcase or custom input. Time is CPU time (user+sys); memory is peak RSS."""
    out_path = workdir / "stdout.txt"
    err_path = workdir / "stderr.txt"
    setup = _child_setup(
        cpu_s=math.ceil(time_limit_ms / 1000) + 1,
        as_bytes=(memory_limit_mb + AS_SLACK_MB) * MIB if use_rlimit_as else None,
        fsize_bytes=max_output_bytes + 1,
        nproc=MAX_PROCESSES,
    )
    with stdin_path.open("rb") as fin, out_path.open("wb") as fout, err_path.open("wb") as ferr:
        start = time.monotonic()
        proc = subprocess.Popen(
            list(command),
            cwd=workdir,
            env=_env(workdir),
            stdin=fin,
            stdout=fout,
            stderr=ferr,
            preexec_fn=setup,
        )
        pid = proc.pid
        deadline = start + time_limit_ms / 1000 + WALL_GRACE_SECONDS
        killed = False
        while True:
            done, status, usage = os.wait4(pid, os.WNOHANG)
            if done:
                break
            if time.monotonic() > deadline:
                _kill_group(pid)
                killed = True
                _, status, usage = os.wait4(pid, 0)
                break
            time.sleep(0.002)
        _kill_group(pid)  # clean up any leftover children

    cpu_ms = int(round((usage.ru_utime + usage.ru_stime) * 1000))
    signal_num = os.WTERMSIG(status) if os.WIFSIGNALED(status) else None
    exit_code = None if signal_num is not None else os.WEXITSTATUS(status)

    truncated = out_path.stat().st_size > max_output_bytes
    if truncated or signal_num == signal.SIGXFSZ:
        # Output limit hit. C++ gets SIGXFSZ; Python ignores that signal and fails with
        # OSError(EFBIG) instead, so a non-zero exit here is the limit, not a real RE.
        truncated, signal_num, exit_code = True, None, 0

    with out_path.open("rb") as f:
        stdout = f.read(max_output_bytes).decode("utf-8", errors="replace")
    with err_path.open("rb") as f:
        stderr = f.read(max_stderr_bytes).decode("utf-8", errors="replace")

    timed_out = killed or cpu_ms > time_limit_ms or signal_num == signal.SIGXCPU
    failed = signal_num is not None or exit_code != 0
    limit_kb = memory_limit_mb * 1024
    memory_exceeded = usage.ru_maxrss > limit_kb or (
        failed and any(marker in stderr for marker in MEMORY_MARKERS)
    )
    return RunResult(
        timed_out=timed_out,
        memory_exceeded=memory_exceeded,
        exit_code=exit_code,
        signal_num=signal_num,
        stdout=stdout,
        output_truncated=truncated,
        time_ms=max(cpu_ms, time_limit_ms) if timed_out else cpu_ms,
        memory_kb=max(usage.ru_maxrss, limit_kb) if memory_exceeded else usage.ru_maxrss,
        stderr=stderr,
    )
