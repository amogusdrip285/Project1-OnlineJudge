"""Language configs loaded from judge/languages.yaml (MASTER_PLAN §7.4)."""

from dataclasses import dataclass
from pathlib import Path

import yaml

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "languages.yaml"


@dataclass(frozen=True)
class LanguageConfig:
    name: str
    source_file: str
    compile: tuple[str, ...] | None
    run: tuple[str, ...]


def load_languages(path: Path | None = None) -> dict[str, LanguageConfig]:
    raw = yaml.safe_load((path or DEFAULT_PATH).read_text(encoding="utf-8"))
    languages: dict[str, LanguageConfig] = {}
    for name, cfg in raw.items():
        compile_cmd = cfg.get("compile")
        languages[name] = LanguageConfig(
            name=name,
            source_file=cfg["source_file"],
            compile=tuple(compile_cmd) if compile_cmd else None,
            run=tuple(cfg["run"]),
        )
    return languages
