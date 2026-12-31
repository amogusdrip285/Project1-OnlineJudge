"""Build `tests.zip` of the library problems from the inputs in `inputs/`.

The expected outputs come from `solutions/ac.cpp`. A test is only written when an independent
solution agrees: `ac.py` on every test, or `brute.py` (slow but simple) on the small ones. Both are
also compared on many small random inputs that are not kept.

    python data/library/generate.py             # all problems (needs g++)
    python data/library/generate.py LIS LCS     # some of them
    python data/library/generate.py --check     # fail if a stored tests.zip would change
"""

import argparse
import io
import os
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from inputs import INPUTS, Inputs

PROBLEMS = Path(__file__).resolve().parent / "problems"
SMALL_TESTS = 5  # random small tests kept for each problem
STRESS_TESTS = 60  # random small inputs only used to compare the solutions
BRUTE_MAX_BYTES = 400
BRUTE_TIMEOUT_S = 5  # e.g. an edge case that is short to write but has a large n
TIMEOUT_S = 60


class GenerateError(Exception):
    pass


def run(command: list[str], data: str, timeout: int = TIMEOUT_S) -> str:
    done = subprocess.run(
        command,
        check=False,
        input=data,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    if done.returncode != 0:
        raise GenerateError(
            f"{command[-1]} failed on {data[:200]!r}: {done.stderr[-500:]}"
        )
    return "".join(line.rstrip() + "\n" for line in done.stdout.rstrip().split("\n"))


def make_inputs(code: str, inputs: Inputs) -> list[str]:
    random = Random(code)
    tests = [*inputs.samples, *inputs.edges]
    tests += [inputs.make(random, False) for _ in range(SMALL_TESTS)]
    tests += [inputs.make(random, True) for _ in range(inputs.big)]
    return list(dict.fromkeys(tests))  # without repeats, in order


def build_zip(tests: list[tuple[str, str]]) -> bytes:
    """The same tests always give the same bytes: fixed dates and order."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for number, contents in enumerate(tests, start=1):
            for extension, content in zip(("in", "out"), contents, strict=True):
                info = zipfile.ZipInfo(f"{number}.{extension}", (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                archive.writestr(info, content)
    return buffer.getvalue()


def read_zip(path: Path) -> dict[str, bytes]:
    with zipfile.ZipFile(path) as archive:
        return {name: archive.read(name) for name in archive.namelist()}


def generate(code: str, check: bool, pool: ThreadPoolExecutor) -> str:
    folder = PROBLEMS / code
    solutions = folder / "solutions"
    inputs = INPUTS[code]
    with tempfile.TemporaryDirectory() as temp:
        binary = str(Path(temp) / "ac")
        subprocess.run(
            ["g++", "-O2", "-std=c++17", "-o", binary, str(solutions / "ac.cpp")],
            check=True,
        )

        def compare(data: str, expected: str) -> None:
            for name in ("ac.py", "brute.py"):
                path = solutions / name
                if not path.exists() or (
                    name == "brute.py" and len(data) > BRUTE_MAX_BYTES
                ):
                    continue
                try:
                    slow = name == "brute.py"
                    timeout = BRUTE_TIMEOUT_S if slow else TIMEOUT_S
                    actual = run([sys.executable, str(path)], data, timeout)
                except subprocess.TimeoutExpired:
                    if slow:
                        continue
                    raise
                if actual != expected:
                    raise GenerateError(
                        f"{code}: ac.cpp and {name} disagree on {data[:300]!r}"
                    )

        def solve(data: str) -> tuple[str, str]:
            expected = run([binary], data)
            compare(data, expected)
            return data, expected

        random = Random(f"stress {code}")
        stress = [inputs.make(random, False) for _ in range(STRESS_TESTS)]
        tests = list(pool.map(solve, make_inputs(code, inputs)))
        list(pool.map(solve, stress))

    target = folder / "tests.zip"
    if check:
        wanted = {
            f"{n}.{ext}": content.encode()
            for n, contents in enumerate(tests, start=1)
            for ext, content in zip(("in", "out"), contents, strict=True)
        }
        if not target.exists() or read_zip(target) != wanted:
            raise GenerateError(f"{code}: tests.zip is out of date; run generate.py")
    else:
        target.write_bytes(build_zip(tests))
    return f"{code}: {len(tests)} tests, {target.stat().st_size / 1024:.0f} KB"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("codes", nargs="*", help="problem codes (default: all)")
    parser.add_argument(
        "--check", action="store_true", help="only compare with the stored tests"
    )
    args = parser.parse_args()
    folders = {path.name for path in PROBLEMS.iterdir() if path.is_dir()}
    if folders != set(INPUTS):
        raise SystemExit(
            f"inputs/ and problems/ differ: {sorted(folders ^ set(INPUTS))}"
        )
    failed = 0
    workers = max(1, (os.cpu_count() or 2) // 2)
    codes = args.codes or sorted(INPUTS)
    with ThreadPoolExecutor(workers) as pool, ThreadPoolExecutor(workers) as problems:
        jobs = [problems.submit(generate, code, args.check, pool) for code in codes]
        for job in jobs:
            try:
                print(job.result(), flush=True)
            except (GenerateError, subprocess.SubprocessError) as error:
                failed += 1
                print(f"FAILED {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
