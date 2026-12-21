"""Language configs loaded from judge/languages.yaml (MASTER_PLAN §7.4, FEATURES §4 F4)."""

import math
from dataclasses import dataclass
from pathlib import Path

import yaml

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "languages.yaml"
ALLOWED_KEYS = {"source_file", "compile", "run", "time_multiplier", "memory_by_jvm"}


@dataclass(frozen=True)
class LanguageConfig:
    name: str
    source_file: str
    compile: tuple[str, ...] | None
    run: tuple[str, ...]
    time_multiplier: float = 1.0
    memory_by_jvm: bool = False

    def effective_time_limit_ms(self, time_limit_ms: int) -> int:
        """Apply this language's time multiplier (FEATURES §4 F4)."""
        return max(1, int(round(time_limit_ms * self.time_multiplier)))

    def run_command(self, memory_limit_mb: int) -> tuple[str, ...]:
        """Expand {memory_limit_mb} placeholders (e.g. Java -Xmx) in the run command."""
        return tuple(arg.format(memory_limit_mb=memory_limit_mb) for arg in self.run)


def _command(name: str, key: str, value: object) -> tuple[str, ...]:
    if not isinstance(value, list) or not value or not all(isinstance(v, str) for v in value):
        raise ValueError(f"language {name!r}: {key!r} must be a non-empty list of strings")
    return tuple(value)


def _parse_multiplier(name: str, value: object) -> float:
    if value is None:
        return 1.0
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ValueError(f"language {name!r}: 'time_multiplier' must be a positive number")
    result = float(value)
    if not math.isfinite(result) or result <= 0:
        raise ValueError(f"language {name!r}: 'time_multiplier' must be a positive number")
    return result


def _parse_bool(name: str, key: str, value: object, default: bool = False) -> bool:
    if value is None:
        return default
    if not isinstance(value, bool):
        raise ValueError(f"language {name!r}: {key!r} must be a boolean")
    return value


def _parse(name: str, cfg: object) -> LanguageConfig:
    if not isinstance(cfg, dict):
        raise ValueError(f"language {name!r}: config must be a mapping")
    unknown = set(cfg) - ALLOWED_KEYS
    if unknown:
        raise ValueError(f"language {name!r}: unknown keys {sorted(unknown)}")
    source_file = cfg.get("source_file")
    if not isinstance(source_file, str) or not source_file or "/" in source_file:
        raise ValueError(f"language {name!r}: 'source_file' must be a plain file name")
    compile_cmd = cfg.get("compile")
    run_cmd = _command(name, "run", cfg.get("run"))
    lang = LanguageConfig(
        name=name,
        source_file=source_file,
        compile=None if compile_cmd is None else _command(name, "compile", compile_cmd),
        run=run_cmd,
        time_multiplier=_parse_multiplier(name, cfg.get("time_multiplier")),
        memory_by_jvm=_parse_bool(name, "memory_by_jvm", cfg.get("memory_by_jvm")),
    )
    try:
        lang.run_command(256)
    except (KeyError, IndexError, ValueError) as exc:
        raise ValueError(f"language {name!r}: invalid placeholder in 'run': {exc}") from exc
    return lang


def load_languages(path: Path | None = None) -> dict[str, LanguageConfig]:
    """Load and validate languages.yaml. Raises ValueError on a malformed file."""
    raw = yaml.safe_load((path or DEFAULT_PATH).read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or not raw:
        raise ValueError("languages.yaml must map language names to configs")
    return {str(name): _parse(str(name), cfg) for name, cfg in raw.items()}
