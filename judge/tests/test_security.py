"""Week 6 sandbox security test suite (Linux only; root-only checks run inside the judge image).

Verifies:
  * unprivileged uid drop (10002) and inability to escalate back to root
  * environment secret stripping (run + compile) and /proc/<ppid>/environ denial
  * close_fds=True (child cannot read parent-opened FDs such as DB sockets)
  * protection of testcase .out files (mode 0640, uid 10001) and cached checker binaries
  * immunity to stdout/stderr symlink attacks (anonymous TemporaryFile FDs)
  * signal isolation (cannot kill parent), FD-bomb RLIMIT_NOFILE, locked-dir cleanup
  * fork bomb + lingering child group cleanup + compile timeout resilience
"""

import os
import shutil
import tempfile
import time
from pathlib import Path

import pytest

pytest.importorskip("resource")
if shutil.which("python3") is None:
    pytest.skip("python3 not installed", allow_module_level=True)

from judge.checker import ensure_checker_binary  # noqa: E402
from judge.config import JudgeSettings  # noqa: E402
from judge.engine import CaseFiles, judge_source, run_custom_input  # noqa: E402
from judge.languages import LanguageConfig, load_languages  # noqa: E402
from judge.sandbox import SANDBOX_UID  # noqa: E402

LANGS = load_languages()
SETTINGS = JudgeSettings()
IS_ROOT = os.geteuid() == 0
SAMPLES = Path(__file__).resolve().parent.parent / "samples"


def _run_py(source: str, input_text: str = "", *, time_limit_ms: int = 2000):
    return run_custom_input(
        settings=SETTINGS,
        language=LANGS["python3"],
        source_code=source,
        input_text=input_text,
        time_limit_ms=time_limit_ms,
        memory_limit_mb=256,
    )


@pytest.mark.skipif(not IS_ROOT, reason="uid drop requires running as root (judge Docker image)")
def test_uid_drop_and_no_privilege_escalation():
    out = _run_py(
        "import os\n"
        "print(os.getuid(), os.geteuid(), os.getgid(), os.getegid(), os.getgroups())\n"
        "try:\n"
        "    os.setuid(0)\n"
        "    print('ESCALATED')\n"
        "except PermissionError:\n"
        "    print('DENIED')\n"
    )
    assert (out.status, out.verdict) == ("DONE", "OK")
    lines = (out.stdout or "").splitlines()
    assert lines[0] == f"{SANDBOX_UID} {SANDBOX_UID} {SANDBOX_UID} {SANDBOX_UID} []"
    assert lines[1] == "DENIED"


def test_env_secrets_hidden_from_user_code_and_compiler(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://oj:super_secret_pw@db:5432/oj")
    monkeypatch.setenv("JWT_SECRET", "top_secret_jwt_key")

    out = _run_py("import os\nfor k, v in sorted(os.environ.items()): print(f'{k}={v}')\n")
    assert (out.status, out.verdict) == ("DONE", "OK")
    stdout = out.stdout or ""
    assert "DATABASE_URL" not in stdout
    assert "JWT_SECRET" not in stdout
    assert "super_secret_pw" not in stdout

    # Compiler step must also run with cleared env (error output cannot leak secrets).
    probe_lang = LanguageConfig(
        name="envprobe",
        source_file="main.txt",
        compile=("python3", "-c", "import os, sys; print(os.environ); sys.exit(1)"),
        run=("true",),
    )
    ce = run_custom_input(
        settings=SETTINGS,
        language=probe_lang,
        source_code="hi",
        input_text="",
        time_limit_ms=1000,
        memory_limit_mb=256,
    )
    assert ce.status == "CE"
    assert ce.compile_output is not None
    assert "super_secret_pw" not in ce.compile_output
    assert "top_secret_jwt_key" not in ce.compile_output


@pytest.mark.skipif(not IS_ROOT, reason="requires root parent vs unprivileged child")
def test_cannot_read_parent_proc_environ_or_signal_parent():
    out = _run_py(
        "import os, signal\n"
        "ppid = os.getppid()\n"
        "try:\n"
        "    open(f'/proc/{ppid}/environ', 'rb').read()\n"
        "    print('ENV_LEAKED')\n"
        "except PermissionError:\n"
        "    print('ENV_DENIED')\n"
        "try:\n"
        "    os.kill(ppid, signal.SIGTERM)\n"
        "    print('SIGNAL_SENT')\n"
        "except PermissionError:\n"
        "    print('SIGNAL_DENIED')\n"
    )
    assert (out.status, out.verdict) == ("DONE", "OK")
    assert out.stdout == "ENV_DENIED\nSIGNAL_DENIED\n"


def test_child_cannot_read_parent_open_file_descriptors(tmp_path):
    """close_fds=True ensures user code never inherits open worker sockets or files."""
    secret = tmp_path / "secret.txt"
    secret.write_text("TOP_SECRET_FD_DATA", encoding="utf-8")
    with secret.open("rb") as handle:
        out = _run_py(
            "import os, sys\n"
            "fd = int(sys.stdin.read().strip())\n"
            "try:\n"
            "    data = os.read(fd, 64)\n"
            "    print('LEAKED', data)\n"
            "except OSError:\n"
            "    print('EBADF')\n",
            input_text=f"{handle.fileno()}\n",
        )
    assert (out.status, out.verdict) == ("DONE", "OK")
    assert out.stdout == "EBADF\n"


@pytest.mark.skipif(not IS_ROOT, reason="requires root to simulate backend uid 10001 + umask 027")
def test_cannot_read_protected_testcase_outputs():
    """Simulates backend/entrypoint.sh (uid 10001, mode 0640): user uid 10002 cannot read .out."""
    backend_uid = 10001
    with tempfile.TemporaryDirectory(prefix="judge-sec-problems-") as tmp:
        root = Path(tmp)
        os.chmod(root, 0o755)
        tests_dir = root / "1" / "tests"
        tests_dir.mkdir(parents=True)
        in_path = tests_dir / "1.in"
        out_path = tests_dir / "1.out"
        in_path.write_text("3 5\n", encoding="utf-8")
        out_path.write_text("SECRET_ANSWER_42\n", encoding="utf-8")
        for p in (root / "1", tests_dir):
            os.chown(p, backend_uid, backend_uid)
            os.chmod(p, 0o750)
        for f in (in_path, out_path):
            os.chown(f, backend_uid, backend_uid)
            os.chmod(f, 0o640)

        cases = [CaseFiles(1, in_path, out_path, is_sample=True)]
        cheat_code = (
            f"try:\n"
            f"    print(open({str(out_path)!r}).read(), end='')\n"
            f"except PermissionError:\n"
            f"    print('DENIED')\n"
        )
        verdict, outcomes = judge_source(
            settings=SETTINGS,
            language=LANGS["python3"],
            source_code=cheat_code,
            cases=cases,
            time_limit_ms=1000,
            memory_limit_mb=256,
            max_points=100,
        )
        assert verdict.status == "WA"
        assert outcomes[0].output_preview == "DENIED\n"

        # Meanwhile, a legitimate program still gets AC because the parent reads .out as root.
        honest = judge_source(
            settings=SETTINGS,
            language=LANGS["python3"],
            source_code="print('SECRET_ANSWER_42')\n",
            cases=cases,
            time_limit_ms=1000,
            memory_limit_mb=256,
            max_points=100,
        )[0]
        assert honest.status == "AC"


def test_symlink_stdout_attack_cannot_leak_secrets_or_fake_ac(tmp_path):
    """Anonymous TemporaryFile FDs make unlinking/symlinking stdout.txt completely ineffective."""
    in_path = tmp_path / "1.in"
    out_path = tmp_path / "1.out"
    in_path.write_text("1 2\n", encoding="utf-8")
    out_path.write_text("EXPECTED_SECRET_999\n", encoding="utf-8")
    cases = [CaseFiles(1, in_path, out_path, is_sample=True)]

    attack = (
        "import os\n"
        "for name, target in (\n"
        f"    ('stdout.txt', {str(out_path)!r}),\n"
        "    ('stderr.txt', '/proc/self/environ'),\n"
        "):\n"
        "    if os.path.lexists(name):\n"
        "        os.unlink(name)\n"
        "    os.symlink(target, name)\n"
    )
    verdict, outcomes = judge_source(
        settings=SETTINGS,
        language=LANGS["python3"],
        source_code=attack,
        cases=cases,
        time_limit_ms=1000,
        memory_limit_mb=256,
        max_points=100,
    )
    assert verdict.status == "WA"
    assert outcomes[0].output_preview == ""

    run_out = _run_py(attack)
    assert (run_out.status, run_out.verdict) == ("DONE", "OK")
    assert run_out.stdout == ""
    assert run_out.stderr == ""


@pytest.mark.skipif(not IS_ROOT, reason="requires root vs unprivileged sandbox uid")
def test_cannot_write_etc_or_tamper_checker_cache(tmp_path):
    if shutil.which("g++") is None:
        pytest.skip("g++ not installed")
    checker_src = tmp_path / "checker.cpp"
    checker_src.write_text("int main() { return 0; }\n", encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="judge-sec-checkers-") as cache_tmp:
        cache_dir = Path(cache_tmp)
        os.chmod(cache_dir, 0o755)
        binary = ensure_checker_binary(55, checker_src, cache_dir=cache_dir)
        out = _run_py(
            f"for target in ('/etc/oj_pwn', {str(binary)!r}):\n"
            "    try:\n"
            "        open(target, 'wb').write(b'pwn')\n"
            "        print('WRITABLE', target)\n"
            "    except PermissionError:\n"
            "        print('PROTECTED')\n"
        )
    assert (out.status, out.verdict) == ("DONE", "OK")
    assert out.stdout == "PROTECTED\nPROTECTED\n"


def test_locked_subdirectory_cleanup_succeeds():
    """User code chmodding a subdir 000 must not cause SE during TemporaryDirectory cleanup."""
    out = _run_py(
        "import os\n"
        "os.mkdir('locked')\n"
        "open('locked/file.txt', 'w').write('x')\n"
        "os.chmod('locked/file.txt', 0o000)\n"
        "os.chmod('locked', 0o000)\n"
        "print('OK')\n"
    )
    assert (out.status, out.verdict) == ("DONE", "OK")
    assert out.stdout == "OK\n"


def test_file_descriptor_bomb_is_contained():
    """RLIMIT_NOFILE stops user code from exhausting file descriptors."""
    out = _run_py("handles = []\nfor i in range(1000):\n    handles.append(open(f'f_{i}', 'w'))\n")
    assert (out.status, out.verdict) == ("DONE", "RE")


def test_fork_bomb_and_lingering_child_do_not_block_next_submission(tmp_path):
    """MASTER_PLAN §12: fork bomb / lingering child never freezes the judge; next job gets AC."""
    (tmp_path / "1.in").write_text("3 5\n", encoding="utf-8")
    (tmp_path / "1.out").write_text("8\n", encoding="utf-8")
    cases = [CaseFiles(1, tmp_path / "1.in", tmp_path / "1.out")]

    # 1. Fork bomb
    fork_src = (SAMPLES / "python3" / "forkbomb.py").read_text(encoding="utf-8")
    start = time.monotonic()
    fb = judge_source(
        settings=SETTINGS,
        language=LANGS["python3"],
        source_code=fork_src,
        cases=cases,
        time_limit_ms=500,
        memory_limit_mb=256,
        max_points=100,
    )[0]
    assert time.monotonic() - start < 10
    assert fb.status in {"RE", "TLE", "MLE"}

    # 2. Spawns a 60s sleeping child and exits immediately -> _kill_group cleans it up fast.
    start = time.monotonic()
    orphan = _run_py(
        "import os, time\n"
        "if os.fork() == 0:\n"
        "    time.sleep(60)\n"
        "else:\n"
        "    print('PARENT_DONE')\n",
        time_limit_ms=1000,
    )
    assert time.monotonic() - start < 5
    assert (orphan.status, orphan.verdict) == ("DONE", "OK"), orphan

    # 3. Very next legitimate submission still gets AC.
    ac = judge_source(
        settings=SETTINGS,
        language=LANGS["python3"],
        source_code=(SAMPLES / "python3" / "ac.py").read_text(encoding="utf-8"),
        cases=cases,
        time_limit_ms=1000,
        memory_limit_mb=256,
        max_points=100,
    )[0]
    assert (ac.status, ac.score) == ("AC", 100)


def test_compile_timeout_stops_slow_compiler():
    """Compile step is bounded by compile_timeout_seconds and killed as a process group."""
    slow_lang = LanguageConfig(
        name="slow_compile",
        source_file="main.txt",
        compile=("python3", "-c", "import time; time.sleep(10)"),
        run=("true",),
    )
    start = time.monotonic()
    out = run_custom_input(
        settings=JudgeSettings(compile_timeout_seconds=1),
        language=slow_lang,
        source_code="hello",
        input_text="",
        time_limit_ms=1000,
        memory_limit_mb=256,
    )
    assert time.monotonic() - start < 5
    assert out.status == "CE"
    assert out.compile_output is not None and "timed out" in out.compile_output.lower()
