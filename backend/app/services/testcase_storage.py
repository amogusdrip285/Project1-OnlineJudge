"""Testcase files under PROBLEMS_DIR (MASTER_PLAN §5): reading samples, validating an uploaded
zip, and swapping a problem's `tests/` folder in atomically with the DB commit."""

import io
import logging
import re
import shutil
import struct
import uuid
import zipfile
import zlib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)

SAMPLE_MAX_BYTES = 4096
MAX_UNZIPPED_BYTES = 50 * 1024 * 1024  # stops zip bombs (PERSON_A §4)
MAX_TESTCASES = 500
MAX_ZIP_ENTRIES = 2 * MAX_TESTCASES
# 1..9999, no leading zeros, so `01.in` and `1.in` can't both claim test 1.
TESTCASE_NAME = re.compile(r"([1-9][0-9]{0,3})\.(in|out)")  # used with fullmatch
FORBIDDEN_NAME_PARTS = ("/", "\\", "..")
TESTS_FOLDER = "tests"
ALLOWED_COMPRESSION = (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
ENCRYPTED_FLAG = 0x1


class InvalidTestcaseZip(ValueError):
    """The uploaded zip breaks a rule; the message is safe to show to the admin."""


@dataclass(frozen=True)
class UploadedTest:
    order_index: int
    input: bytes
    output: bytes


def resolve_inside(base_dir: str | Path, relative_path: str) -> Path:
    """Join and refuse any path that escapes `base_dir` (e.g. `../../etc/passwd`)."""
    base = Path(base_dir).resolve()
    target = (base / relative_path).resolve()
    if not target.is_relative_to(base):
        raise ValueError(f"path escapes the problems directory: {relative_path}")
    return target


def read_sample_file(base_dir: str | Path, relative_path: str) -> str | None:
    """First 4 KB of a testcase file as text, or None (logged) if it can't be read."""
    try:
        path = resolve_inside(base_dir, relative_path)
        with path.open("rb") as handle:
            data = handle.read(SAMPLE_MAX_BYTES)
    except (OSError, ValueError) as exc:
        logger.warning("Cannot read sample testcase %s: %s", relative_path, exc)
        return None
    return data.decode("utf-8", errors="replace")


def normalize_newlines(data: bytes) -> bytes:
    """CRLF → LF: Windows editors save CRLF, which causes false WA verdicts (MASTER_PLAN §5)."""
    return data.replace(b"\r\n", b"\n")


def testcase_paths(problem_id: int, order_index: int) -> tuple[str, str]:
    """(input_path, output_path) relative to PROBLEMS_DIR, as stored in `testcases`."""
    folder = f"{problem_id}/{TESTS_FOLDER}"
    return f"{folder}/{order_index}.in", f"{folder}/{order_index}.out"


def _check_entry_name(name: str) -> re.Match[str]:
    if any(part in name for part in FORBIDDEN_NAME_PARTS):
        raise InvalidTestcaseZip(f"Path not allowed in zip: {name!r} (files must be at the root)")
    match = TESTCASE_NAME.fullmatch(name)
    if match is None:
        raise InvalidTestcaseZip(f"Unexpected file {name!r}: expected names like 1.in, 1.out")
    return match


def _read_entries(archive: zipfile.ZipFile, max_unzipped_bytes: int) -> dict[str, bytes]:
    infos = archive.infolist()
    if not infos:
        raise InvalidTestcaseZip("The zip is empty")
    if len(infos) > MAX_ZIP_ENTRIES:
        raise InvalidTestcaseZip(f"Too many files (max {MAX_TESTCASES} tests)")
    # Checking the declared sizes is enough: zipfile never returns more bytes than an entry
    # declares, and an entry whose data doesn't match its declared size fails the CRC check.
    if sum(info.file_size for info in infos) > max_unzipped_bytes:
        raise InvalidTestcaseZip("Testcases are too large once unzipped")

    files: dict[str, bytes] = {}
    for info in infos:
        _check_entry_name(info.filename)
        if info.filename in files:
            raise InvalidTestcaseZip(f"Duplicate file {info.filename!r}")
        if info.flag_bits & ENCRYPTED_FLAG:
            raise InvalidTestcaseZip("Password-protected zips are not supported")
        if info.compress_type not in ALLOWED_COMPRESSION:
            raise InvalidTestcaseZip("Unsupported compression: use a normal (deflate) zip")
        files[info.filename] = normalize_newlines(archive.read(info))
    return files


def _pair_up(files: dict[str, bytes]) -> list[UploadedTest]:
    numbers = sorted({int(_check_entry_name(name).group(1)) for name in files})
    for expected, number in enumerate(numbers, start=1):
        if number != expected:
            raise InvalidTestcaseZip(f"Test {expected} is missing: tests must be numbered 1..n")
    pairs = []
    for number in numbers:
        input_name, output_name = f"{number}.in", f"{number}.out"
        if input_name not in files or output_name not in files:
            raise InvalidTestcaseZip(f"Test {number} needs both {input_name} and {output_name}")
        pairs.append(UploadedTest(number, files[input_name], files[output_name]))
    return pairs


def parse_testcase_zip(
    data: bytes, max_unzipped_bytes: int = MAX_UNZIPPED_BYTES
) -> list[UploadedTest]:
    """Validate a testcase zip (MASTER_PLAN §5) and return its pairs ordered 1..n.

    Raises InvalidTestcaseZip for anything the admin must fix.
    """
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            files = _read_entries(archive, max_unzipped_bytes)
    except InvalidTestcaseZip:
        raise
    except (zipfile.BadZipFile, zlib.error, EOFError, struct.error, OverflowError) as exc:
        raise InvalidTestcaseZip("The file is not a valid zip archive") from exc
    return _pair_up(files)


def _write_pairs(folder: Path, pairs: list[UploadedTest]) -> None:
    folder.mkdir(parents=True)
    for pair in pairs:
        (folder / f"{pair.order_index}.in").write_bytes(pair.input)
        (folder / f"{pair.order_index}.out").write_bytes(pair.output)


def _remove_tree(path: Path) -> None:
    shutil.rmtree(path, ignore_errors=True)
    if path.exists():
        logger.warning("Could not delete %s (a file may be open); remove it by hand", path)


def _restore(live: Path, backup: Path, failed: Path, moved_old: bool, installed_new: bool) -> bool:
    """Put the old folder back after a failed install. False (logged) if that is impossible."""
    try:
        if installed_new:
            live.rename(failed)  # rename, not delete: a half-deleted folder can't block restore
        if moved_old:
            backup.rename(live)
    except OSError:
        logger.critical(
            "Could not restore old testcases; they are kept in %s", backup, exc_info=True
        )
        return False
    return True


def install_tests(
    problems_dir: str | Path, problem_id: int, pairs: list[UploadedTest], commit: Callable[[], None]
) -> None:
    """Replace `<problem_id>/tests/` with `pairs`, together with the DB change in `commit`.

    The new files are written to a staging folder, swapped in by renames, then `commit` runs.
    If anything fails, the old folder is renamed back and the original error is re-raised; if
    even that fails, the old files are kept in a `.tests-old-*` folder and a CRITICAL is logged.

    Known limits (MVP): a judge reading between the swap and the commit can see the new files
    with the old rows; and if `commit` fails after the server already committed (connection
    lost), the files are rolled back while the rows are new — re-upload to fix.
    """
    base = resolve_inside(problems_dir, str(problem_id))
    token = uuid.uuid4().hex
    live = base / TESTS_FOLDER
    staging = base / f".{TESTS_FOLDER}-new-{token}"
    backup = base / f".{TESTS_FOLDER}-old-{token}"
    failed = base / f".{TESTS_FOLDER}-failed-{token}"
    moved_old = installed_new = False
    keep_backup = False
    try:
        _write_pairs(staging, pairs)
        if live.exists():
            live.rename(backup)
            moved_old = True
        staging.rename(live)
        installed_new = True
        commit()
    except BaseException:
        keep_backup = not _restore(live, backup, failed, moved_old, installed_new)
        raise
    finally:
        for leftover in (staging, failed) if keep_backup else (staging, failed, backup):
            if leftover.exists():
                _remove_tree(leftover)


CHECKER_FILE = "checker.cpp"


def checker_exists(problems_dir: str | Path, problem_id: int) -> bool:
    return resolve_inside(problems_dir, f"{problem_id}/{CHECKER_FILE}").is_file()


def write_checker(problems_dir: str | Path, problem_id: int, source: bytes) -> None:
    """F9: save `<problem_id>/checker.cpp` atomically (write a temp file, then rename), so
    the judge never compiles a half-written checker."""
    folder = resolve_inside(problems_dir, str(problem_id))
    folder.mkdir(parents=True, exist_ok=True)
    temp = folder / f".{CHECKER_FILE}-{uuid.uuid4().hex}"
    try:
        temp.write_bytes(normalize_newlines(source))
        temp.replace(folder / CHECKER_FILE)
    finally:
        temp.unlink(missing_ok=True)
