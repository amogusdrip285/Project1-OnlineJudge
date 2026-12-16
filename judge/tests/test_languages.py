from pathlib import Path

import pytest

from judge.languages import load_languages

BACKEND_CONSTANTS = Path(__file__).resolve().parents[2] / "backend" / "app" / "constants.py"


def test_default_file_loads():
    langs = load_languages()
    assert set(langs) == {"cpp17", "python3"}
    cpp = langs["cpp17"]
    assert cpp.source_file == "main.cpp"
    assert cpp.compile is not None and cpp.compile[0] == "g++"
    assert cpp.run == ("./main",)
    py = langs["python3"]
    assert py.source_file == "main.py"
    assert py.run == ("python3", "main.py")


def test_matches_backend_languages():
    """MASTER_PLAN §7.4: a language must exist in the judge AND in the backend list."""
    if not BACKEND_CONSTANTS.is_file():
        pytest.skip("backend/ not available (running inside the judge image)")
    namespace: dict[str, object] = {}
    exec(BACKEND_CONSTANTS.read_text(encoding="utf-8"), namespace)  # trusted repo file
    assert set(load_languages()) == set(namespace["LANGUAGES"])


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "languages.yaml"
    path.write_text(text, encoding="utf-8")
    return path


def test_null_compile_is_allowed(tmp_path):
    langs = load_languages(
        write(tmp_path, "py:\n  source_file: a.py\n  compile: null\n  run: [python3, a.py]\n")
    )
    assert langs["py"].compile is None


@pytest.mark.parametrize(
    "text",
    [
        "",
        "[]",
        "x:\n  source_file: a.c\n",  # no run
        "x:\n  source_file: a.c\n  run: []\n",  # empty run
        "x:\n  source_file: a.c\n  run: './a'\n",  # string instead of list
        "x:\n  source_file: ../a.c\n  run: [./a]\n",  # path in file name
        "x:\n  source_file: a.c\n  run: [./a]\n  typo: 1\n",  # unknown key
        "x:\n  source_file: a.c\n  compile: [gcc, 1]\n  run: [./a]\n",  # non-string arg
    ],
)
def test_malformed_files_are_rejected(tmp_path, text):
    with pytest.raises(ValueError):
        load_languages(write(tmp_path, text))
