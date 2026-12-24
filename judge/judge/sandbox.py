"""Compile and run untrusted code with resource limits. Linux only.

Isolation layers (the container itself has no internet, see docker-compose `internal` network):
  * child runs in its own session/process group, killed as a group on timeout
  * environment is cleared (the child never sees DATABASE_URL etc.)
  * open FDs are closed (`close_fds=True`), so the child never inherits the DB socket
  * stdout/stderr/compile logs use anonymous unlinked TemporaryFile FDs (blocks symlink attacks)
  * when the judge runs as root, the child drops to an unprivileged uid (10002)
  * rlimits: CPU, address space (unless managed by JVM), file size, process count, open FDs, no core
"""

import contextlib
import math
import os
import resource
import secrets
import shutil
import signal
import subprocess
import tempfile
import time
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

# Pick a unique unprivileged UID per worker process (outside 0 and backend's 10001).
# On Linux, RLIMIT_NPROC is counted per real UID across the host kernel, so scaled judge
# containers (--scale judge=3) MUST NOT share a single UID or a fork bomb in one worker
# would exhaust RLIMIT_NPROC for sibling containers.
SANDBOX_UID_MIN = 20000
SANDBOX_UID_SPAN = 40000
SANDBOX_UID = int(
    os.environ.get("JUDGE_SANDBOX_UID") or (SANDBOX_UID_MIN + secrets.randbelow(SANDBOX_UID_SPAN))
)
MIB = 1024 * 1024
AS_SLACK_MB = 64  # address space needed by the runtime itself, on top of the problem limit
MAX_PROCESSES = 64
MAX_OPEN_FILES = 256  # enough for JVM + compilers, blocks FD-exhaustion bombs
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


def _force_remove(func, path: str, _exc: BaseException) -> None:
    """Restore owner permissions if untrusted code locked a file/dir with chmod 000."""
    with contextlib.suppress(OSError):
        os.chmod(path, 0o700)
    with contextlib.suppress(OSError):
        os.chmod(os.path.dirname(path), 0o700)
    func(path)


@contextlib.contextmanager
def sandbox_tempdir(prefix: str = "judge-") -> Iterator[Path]:
    """Create a per-job workdir that is always cleaned up even if user code chmods it 000."""
    path = Path(tempfile.mkdtemp(prefix=prefix))
    try:
        yield path
    finally:
        shutil.rmtree(path, onexc=_force_remove)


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


def _child_setup(
    *,
    cpu_s: int | None,
    as_bytes: int | None,
    fsize_bytes: int,
    nproc: int,
    nofile: int = MAX_OPEN_FILES,
):
    def setup() -> None:
        os.setsid()
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_FSIZE, (fsize_bytes, fsize_bytes))
        resource.setrlimit(resource.RLIMIT_NPROC, (nproc, nproc))
        _, hard_nofile = resource.getrlimit(resource.RLIMIT_NOFILE)
        capped_nofile = (
            nofile if hard_nofile == resource.RLIM_INFINITY else min(nofile, hard_nofile)
        )
        resource.setrlimit(resource.RLIMIT_NOFILE, (capped_nofile, capped_nofile))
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


def _kill_and_reap_group(pgid: int) -> None:
    """Kill and reap any reparented grandchildren in `pgid` (matters when the worker is PID 1).

    On Linux, unreaped zombies still count against RLIMIT_NPROC for SANDBOX_UID. Using `-pgid`
    ensures we only reap processes from this job's group, never a sibling worker thread's child.
    """
    _kill_group(pgid)
    deadline = time.monotonic() + 1.0
    while True:
        try:
            reaped, _ = os.waitpid(-pgid, os.WNOHANG)
        except ChildProcessError:
            return
        if reaped == 0:
            if time.monotonic() >= deadline:
                return
            _kill_group(pgid)
            time.sleep(0.005)


def compile_source(command: tuple[str, ...], workdir: Path, timeout_s: int) -> tuple[bool, str]:
    """Run the compiler. Returns (success, combined stdout+stderr)."""
    # Anonymous unlinked FD prevents a malicious build from replacing compile.log with a symlink.
    with tempfile.TemporaryFile() as log:
        proc = subprocess.Popen(
            list(command),
            cwd=workdir,
            env=_env(workdir),
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
            close_fds=True,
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
            _kill_and_reap_group(proc.pid)
        log.seek(0)
        text = log.read(COMPILE_LOG_KEEP_BYTES).decode("utf-8", errors="replace")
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
    setup = _child_setup(
        cpu_s=math.ceil(time_limit_ms / 1000) + 1,
        as_bytes=(memory_limit_mb + AS_SLACK_MB) * MIB if use_rlimit_as else None,
        fsize_bytes=max_output_bytes + 1,
        nproc=MAX_PROCESSES,
    )
    # Anonymous unlinked FDs for stdout/stderr: user code cannot symlink them to /proc or .out.
    with (
        stdin_path.open("rb") as fin,
        tempfile.TemporaryFile() as fout,
        tempfile.TemporaryFile() as ferr,
    ):
        start = time.monotonic()
        proc = subprocess.Popen(
            list(command),
            cwd=workdir,
            env=_env(workdir),
            stdin=fin,
            stdout=fout,
            stderr=ferr,
            close_fds=True,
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
        _kill_and_reap_group(pid)  # clean up and reap any leftover children/grandchildren

        cpu_ms = int(round((usage.ru_utime + usage.ru_stime) * 1000))
        signal_num = os.WTERMSIG(status) if os.WIFSIGNALED(status) else None
        exit_code = None if signal_num is not None else os.WEXITSTATUS(status)

        out_size = fout.seek(0, os.SEEK_END)
        truncated = out_size > max_output_bytes
        if truncated or signal_num == signal.SIGXFSZ:
            # Output limit hit. C++ gets SIGXFSZ; Python ignores that signal and fails with
            # OSError(EFBIG) instead, so a non-zero exit here is the limit, not a real RE.
            truncated, signal_num, exit_code = True, None, 0

        fout.seek(0)
        stdout = fout.read(max_output_bytes).decode("utf-8", errors="replace")
        ferr.seek(0)
        stderr = ferr.read(max_stderr_bytes).decode("utf-8", errors="replace")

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
