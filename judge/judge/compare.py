"""Output normalization and comparison rules (MASTER_PLAN §7.3, FEATURES §4 F9)."""

import math


def normalize_output(text: str) -> str:
    """Normalize CRLF line endings, trailing spaces/tabs per line, and trailing empty lines."""
    lines = [line.rstrip(" \t") for line in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def outputs_match(actual: str, expected: str) -> bool:
    """Return True when actual program output matches expected output per exact judge rules."""
    return normalize_output(actual) == normalize_output(expected)


def _parse_finite_float(token: str) -> float | None:
    try:
        value = float(token)
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def outputs_match_float(actual: str, expected: str, epsilon: float = 1e-6) -> bool:
    """F9 float checker: token-by-token compare with abs or relative tolerance `epsilon`.

    Number tokens match when `|a - b| <= eps` or `|a - b| <= eps * |b|`.
    Non-number tokens must match exactly.
    """
    actual_tokens = actual.split()
    expected_tokens = expected.split()
    if len(actual_tokens) != len(expected_tokens):
        return False
    for act, exp in zip(actual_tokens, expected_tokens, strict=True):
        exp_num = _parse_finite_float(exp)
        if exp_num is not None:
            act_num = _parse_finite_float(act)
            if act_num is None:
                return False
            diff = abs(act_num - exp_num)
            if diff > epsilon and diff > epsilon * abs(exp_num):
                return False
        elif act != exp:
            return False
    return True
