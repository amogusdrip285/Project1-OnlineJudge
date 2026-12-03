"""Testcase zip upload: validation rules (MASTER_PLAN §5, PERSON_A §4) and atomic replace."""

import io
import zipfile
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import Settings
from app.models import Problem, Testcase
from app.routers import admin as admin_router
from app.services import admin as admin_service
from app.services import testcase_storage
from app.services.testcase_storage import (
    InvalidTestcaseZip,
    UploadedTest,
    install_tests,
    parse_testcase_zip,
)
from tests.conftest import TEST_JWT_SECRET
from tests.factories import (
    attach,
    auth_header,
    make_contest,
    make_problem,
    make_testcase,
    make_user,
)


def make_zip(files: dict[str, bytes | str]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, content in files.items():
            archive.writestr(name, content)
    return buffer.getvalue()


def pairs_zip(count: int) -> bytes:
    files: dict[str, bytes | str] = {}
    for n in range(1, count + 1):
        files[f"{n}.in"] = f"{n} {n}\r\n"
        files[f"{n}.out"] = f"{2 * n}\r\n"
    return make_zip(files)


# --- parse_testcase_zip ---


def test_parse_returns_ordered_pairs_with_lf_newlines() -> None:
    pairs = parse_testcase_zip(
        make_zip({"2.out": "4\r\n", "1.in": "1 1\r\n", "1.out": "2", "2.in": "2 2"})
    )

    assert [pair.order_index for pair in pairs] == [1, 2]
    assert pairs[0] == UploadedTest(1, b"1 1\n", b"2")
    assert pairs[1].output == b"4\n"


@pytest.mark.parametrize(
    ("files", "message"),
    [
        ({"tests/1.in": "1", "tests/1.out": "1"}, "Path not allowed"),
        ({"..\\1.in": "1"}, "Path not allowed"),
        ({"../1.in": "1"}, "Path not allowed"),
        ({"1.in": "1", "1.out": "1", "readme.txt": "hi"}, "Unexpected file"),
        ({"01.in": "1", "01.out": "1"}, "Unexpected file"),
        ({"0.in": "1", "0.out": "1"}, "Unexpected file"),
        ({"1.in": "1"}, "needs both"),
        ({"1.in": "1", "1.out": "1", "3.in": "3", "3.out": "3"}, "Test 2 is missing"),
        ({"1.in\n": "1", "1.out": "1"}, "Unexpected file"),
        ({}, "empty"),
    ],
)
def test_parse_rejects_bad_archives(files: dict[str, str], message: str) -> None:
    with pytest.raises(InvalidTestcaseZip, match=message):
        parse_testcase_zip(make_zip(files))


def test_parse_rejects_non_zip_data() -> None:
    with pytest.raises(InvalidTestcaseZip, match="not a valid zip"):
        parse_testcase_zip(b"definitely not a zip")


def test_parse_rejects_corrupted_payload() -> None:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_STORED) as archive:
        archive.writestr("1.in", "1" * 100)
        archive.writestr("1.out", "1")
    data = bytearray(buffer.getvalue())
    local_header_size = 30
    data[local_header_size + len("1.in") + 5] ^= 0xFF  # inside 1.in's stored payload → bad CRC

    with pytest.raises(InvalidTestcaseZip, match="not a valid zip"):
        parse_testcase_zip(bytes(data))


def test_parse_rejects_duplicate_entries() -> None:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive, pytest.warns(UserWarning):
        archive.writestr("1.in", "1")
        archive.writestr("1.in", "again")
        archive.writestr("1.out", "1")

    with pytest.raises(InvalidTestcaseZip, match="Duplicate"):
        parse_testcase_zip(buffer.getvalue())


def test_parse_caps_unzipped_size_even_when_compressed_small() -> None:
    bomb = make_zip({"1.in": b"0" * 10_000, "1.out": b"0"})  # compresses to a few bytes

    with pytest.raises(InvalidTestcaseZip, match="too large"):
        parse_testcase_zip(bomb, max_unzipped_bytes=1000)


def test_parse_rejects_entries_whose_declared_size_lies(monkeypatch: pytest.MonkeyPatch) -> None:
    archive = make_zip({"1.in": b"0" * 600, "1.out": b"0" * 600})
    original_infolist = zipfile.ZipFile.infolist

    def lying_infolist(self: zipfile.ZipFile) -> list[zipfile.ZipInfo]:
        infos = original_infolist(self)
        for info in infos:
            info.file_size = 1
        return infos

    monkeypatch.setattr(zipfile.ZipFile, "infolist", lying_infolist)

    with pytest.raises(InvalidTestcaseZip, match="not a valid zip"):
        parse_testcase_zip(archive, max_unzipped_bytes=1000)


def test_parse_rejects_too_many_entries(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(testcase_storage, "MAX_ZIP_ENTRIES", 2)

    with pytest.raises(InvalidTestcaseZip, match="Too many files"):
        parse_testcase_zip(pairs_zip(2))


def test_parse_rejects_unsupported_compression() -> None:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_LZMA) as archive:
        archive.writestr("1.in", "1")
        archive.writestr("1.out", "1")

    with pytest.raises(InvalidTestcaseZip, match="Unsupported compression"):
        parse_testcase_zip(buffer.getvalue())


def test_parse_rejects_encrypted_entries() -> None:
    data = bytearray(pairs_zip(1))
    # zipfile can't write encrypted entries, so set the "encrypted" flag bit by hand in the
    # first central-directory record (signature PK, flags at offset 8).
    central_record = data.index(b"PK")
    data[central_record + 8] |= 0x1

    with pytest.raises(InvalidTestcaseZip, match="Password-protected"):
        parse_testcase_zip(bytes(data))


# --- install_tests ---


def _pairs(*outputs: bytes) -> list[UploadedTest]:
    return [UploadedTest(n, b"in", out) for n, out in enumerate(outputs, start=1)]


def test_install_replaces_the_whole_folder(tmp_path: Path) -> None:
    install_tests(tmp_path, 7, _pairs(b"a", b"b", b"c"), commit=lambda: None)
    install_tests(tmp_path, 7, _pairs(b"x"), commit=lambda: None)

    tests_dir = tmp_path / "7" / "tests"
    assert sorted(p.name for p in tests_dir.iterdir()) == ["1.in", "1.out"]
    assert (tests_dir / "1.out").read_bytes() == b"x"
    assert sorted(p.name for p in (tmp_path / "7").iterdir()) == ["tests"]  # no leftovers


def test_install_restores_old_files_when_commit_fails(tmp_path: Path) -> None:
    install_tests(tmp_path, 7, _pairs(b"old"), commit=lambda: None)

    def failing_commit() -> None:
        raise RuntimeError("db down")

    with pytest.raises(RuntimeError):
        install_tests(tmp_path, 7, _pairs(b"new", b"new"), commit=failing_commit)

    tests_dir = tmp_path / "7" / "tests"
    assert (tests_dir / "1.out").read_bytes() == b"old"
    assert not (tests_dir / "2.in").exists()
    assert sorted(p.name for p in (tmp_path / "7").iterdir()) == ["tests"]


def test_install_failure_on_first_upload_leaves_nothing(tmp_path: Path) -> None:
    def failing_commit() -> None:
        raise RuntimeError("db down")

    with pytest.raises(RuntimeError):
        install_tests(tmp_path, 8, _pairs(b"new"), commit=failing_commit)

    assert list((tmp_path / "8").iterdir()) == []


def test_install_keeps_backup_when_restore_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    install_tests(tmp_path, 9, _pairs(b"old"), commit=lambda: None)
    original_rename = Path.rename

    def rename(self: Path, target: Path) -> Path:
        if self.name.startswith(".tests-old-") and Path(target).name == "tests":
            raise PermissionError("file in use")
        return original_rename(self, target)

    monkeypatch.setattr(Path, "rename", rename)

    def failing_commit() -> None:
        raise RuntimeError("db down")

    with pytest.raises(RuntimeError, match="db down"):  # the original error, not the restore's
        install_tests(tmp_path, 9, _pairs(b"new"), commit=failing_commit)

    backups = [p for p in (tmp_path / "9").iterdir() if p.name.startswith(".tests-old-")]
    assert len(backups) == 1
    assert (backups[0] / "1.out").read_bytes() == b"old"


# --- POST /api/admin/problems/{id}/testcases ---


@pytest.fixture
def admin_headers(db: Session) -> dict[str, str]:
    return auth_header(make_user(db, role="admin"), TEST_JWT_SECRET)


def upload(api: TestClient, problem_id: int, data: bytes, headers: dict[str, str], **form: str):
    return api.post(
        f"/api/admin/problems/{problem_id}/testcases",
        files={"file": ("tests.zip", data, "application/zip")},
        data=form,
        headers=headers,
    )


def _rows(db: Session, problem: Problem) -> list[Testcase]:
    return list(
        db.scalars(
            select(Testcase).where(Testcase.problem_id == problem.id).order_by(Testcase.order_index)
        )
    )


def test_upload_writes_files_and_rows(
    api: TestClient, db: Session, settings: Settings, admin_headers: dict[str, str]
) -> None:
    problem = make_problem(db)

    response = upload(api, problem.id, pairs_zip(3), admin_headers, sample_count="2")

    assert response.status_code == 201
    assert response.json() == {"testcase_count": 3}
    rows = _rows(db, problem)
    assert [(t.order_index, t.is_sample) for t in rows] == [(1, True), (2, True), (3, False)]
    assert rows[0].input_path == f"{problem.id}/tests/1.in"
    written = Path(settings.problems_dir) / rows[2].output_path
    assert written.read_bytes() == b"6\n"  # CRLF normalized


def test_upload_replaces_previous_testcases(
    api: TestClient, db: Session, settings: Settings, admin_headers: dict[str, str]
) -> None:
    problem = make_problem(db)
    upload(api, problem.id, pairs_zip(3), admin_headers)

    response = upload(api, problem.id, pairs_zip(1), admin_headers)

    assert response.status_code == 201
    assert [t.order_index for t in _rows(db, problem)] == [1]
    assert not (Path(settings.problems_dir) / str(problem.id) / "tests" / "3.in").exists()


def test_uploaded_samples_show_on_problem_page(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    contest, problem = make_contest(db), make_problem(db)
    attach(db, contest, problem)
    upload(api, problem.id, pairs_zip(2), admin_headers, sample_count="1")

    detail = api.get(f"/api/contests/{contest.id}/problems/{problem.id}", headers=admin_headers)

    assert detail.json()["samples"] == [{"input": "1 1\n", "output": "2\n"}]


def test_bad_zip_keeps_existing_testcases(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    problem = make_problem(db)
    make_testcase(db, problem, 1)

    response = upload(api, problem.id, make_zip({"1.in": "only input"}), admin_headers)

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"
    assert len(_rows(db, problem)) == 1


def test_sample_count_above_test_count_is_400(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    problem = make_problem(db)

    response = upload(api, problem.id, pairs_zip(2), admin_headers, sample_count="3")

    assert response.status_code == 400
    assert "sample_count" in response.json()["error"]["message"]


def test_negative_sample_count_is_400(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    response = upload(api, make_problem(db).id, pairs_zip(1), admin_headers, sample_count="-1")

    assert response.status_code == 400


def test_upload_unknown_problem_is_404(api: TestClient, admin_headers: dict[str, str]) -> None:
    response = upload(api, 999999999, pairs_zip(1), admin_headers)

    assert response.status_code == 404


def test_upload_without_file_is_400(
    api: TestClient, db: Session, admin_headers: dict[str, str]
) -> None:
    response = api.post(
        f"/api/admin/problems/{make_problem(db).id}/testcases", headers=admin_headers
    )

    assert response.status_code == 400
    assert "file" in response.json()["error"]["message"]


def test_upload_too_large_is_413(
    api: TestClient, db: Session, admin_headers: dict[str, str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(admin_router, "MAX_ZIP_UPLOAD_BYTES", 10)

    response = upload(api, make_problem(db).id, pairs_zip(1), admin_headers)

    assert response.status_code == 413
    assert response.json()["error"]["code"] == "FILE_TOO_LARGE"


def test_students_cannot_upload(api: TestClient, db: Session) -> None:
    headers = auth_header(make_user(db), TEST_JWT_SECRET)

    response = upload(api, make_problem(db).id, pairs_zip(1), headers)

    assert response.status_code == 403


def test_disk_error_is_503_and_rolls_back_the_db(
    api: TestClient, db: Session, admin_headers: dict[str, str], monkeypatch: pytest.MonkeyPatch
) -> None:
    problem = make_problem(db)
    make_testcase(db, problem, 1)
    db.commit()  # existing data, as in a real request (only releases the test SAVEPOINT)

    def broken_install(*_args: object, **_kwargs: object) -> None:
        raise OSError("disk full")

    monkeypatch.setattr(admin_service, "install_tests", broken_install)

    response = upload(api, problem.id, pairs_zip(3), admin_headers)

    assert response.status_code == 503
    assert response.json()["error"]["code"] == "STORAGE_ERROR"
    assert "disk full" not in response.text
    assert [t.order_index for t in _rows(db, problem)] == [1]
