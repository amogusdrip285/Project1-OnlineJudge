from pathlib import Path

import pytest

from judge.languages import load_languages

BACKEND_CONSTANTS = Path(__file__).resolve().parents[2] / "backend" / "app" / "constants.py"


def test_default_file_loads():
    langs = load_languages()
    assert set(langs) == {"cpp17", "python3", "c11", "java17"}

    cpp = langs["cpp17"]
    assert cpp.source_file == "main.cpp"
    assert cpp.compile is not None and cpp.compile[0] == "g++"
    assert cpp.run == ("./main",)
    assert cpp.time_multiplier == 1.0
    assert cpp.memory_by_jvm is False

    py = langs["python3"]
    assert py.source_file == "main.py"
    assert py.run == ("python3", "main.py")
    assert py.time_multiplier == 1.0

    c = langs["c11"]
    assert c.source_file == "main.c"
    assert c.compile is not None and c.compile[0] == "gcc"
    assert c.run == ("./main",)
    assert c.time_multiplier == 1.0
    assert c.memory_by_jvm is False

    java = langs["java17"]
    assert java.source_file == "Main.java"
    assert java.compile is not None and java.compile[0] == "javac"
    assert java.time_multiplier == 2.0
    assert java.memory_by_jvm is True
    assert java.effective_time_limit_ms(1000) == 2000
    assert "-Xmx256m" in java.run_command(256)


def test_matches_backend_languages():
    """MASTER_PLAN §7.4 / FEATURES §4 F4: judge languages must match backend LANGUAGES."""
    if not BACKEND_CONSTANTS.is_file():
        pytest.skip("backend/ not available (running inside the judge image)")
    namespace: dict[str, object] = {}
    exec(BACKEND_CONSTANTS.read_text(encoding="utf-8"), namespace)  # trusted repo file
    assert set(load_languages()) == set(namespace["LANGUAGES"])


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "languages.yaml"
    path.write_text(text, encoding="utf-8")
    return path


def test_null_compile_and_defaults_are_allowed(tmp_path):
    langs = load_languages(
        write(tmp_path, "py:\n  source_file: a.py\n  compile: null\n  run: [python3, a.py]\n")
    )
    assert langs["py"].compile is None
    assert langs["py"].time_multiplier == 1.0
    assert langs["py"].memory_by_jvm is False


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
        "x:\n  source_file: a.c\n  run: [./a]\n  time_multiplier: 0\n",  # non-positive multiplier
        "x:\n  source_file: a.c\n  run: [./a]\n  time_multiplier: -2\n",  # negative multiplier
        "x:\n  source_file: a.c\n  run: [./a]\n  time_multiplier: true\n",  # bool multiplier
        "x:\n  source_file: a.c\n  run: [./a]\n  memory_by_jvm: 'yes'\n",  # non-bool flag
        "x:\n  source_file: a.c\n  run: ['java', '-Xmx{bad_key}m']\n",  # unknown placeholder
    ],
)
def test_malformed_files_are_rejected(tmp_path, text):
    with pytest.raises(ValueError):
        load_languages(write(tmp_path, text))
