"""F11 plagiarism detection via tokenization + k-gram winnowing (MOSS algorithm).

Pure Python, deterministic across runs, supports C, C++, Java and Python (FEATURES §4 F11).
"""

import hashlib
import re
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass

DEFAULT_K = 5
DEFAULT_WINDOW = 4

PYTHON_KEYWORDS = frozenset(
    {
        "False",
        "None",
        "True",
        "and",
        "as",
        "assert",
        "async",
        "await",
        "break",
        "class",
        "continue",
        "def",
        "del",
        "elif",
        "else",
        "except",
        "finally",
        "for",
        "from",
        "global",
        "if",
        "import",
        "in",
        "is",
        "lambda",
        "nonlocal",
        "not",
        "or",
        "pass",
        "raise",
        "return",
        "try",
        "while",
        "with",
        "yield",
    }
)

C_FAMILY_KEYWORDS = frozenset(
    {
        "auto",
        "bool",
        "boolean",
        "break",
        "byte",
        "case",
        "catch",
        "char",
        "class",
        "const",
        "continue",
        "default",
        "do",
        "double",
        "else",
        "enum",
        "extends",
        "false",
        "final",
        "finally",
        "float",
        "for",
        "if",
        "implements",
        "int",
        "interface",
        "long",
        "namespace",
        "new",
        "null",
        "nullptr",
        "private",
        "protected",
        "public",
        "return",
        "short",
        "signed",
        "sizeof",
        "static",
        "struct",
        "switch",
        "template",
        "this",
        "throw",
        "throws",
        "true",
        "try",
        "typedef",
        "typename",
        "unsigned",
        "using",
        "void",
        "volatile",
        "while",
    }
)

_C_BOILERPLATE_RE = re.compile(
    r"^\s*(?:#\s*include\b[^\n]*|import\s+[\w.*]+\s*;|package\s+[\w.]+\s*;)\s*$",
    re.MULTILINE,
)

_PY_TOKEN_RE = re.compile(
    r"""
    (?P<STR>[rRbBfFuU]{0,2}(?:\"\"\"[\s\S]*?\"\"\"|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))
    | (?P<COMMENT>\#[^\n]*)
    | (?P<WS>\s+)
    | (?P<NUM>0[xXoObB][0-9a-fA-F_]+|\d+(?:\.\d*)?(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?)
    | (?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)
    | (?P<OP>//=?|\*\*=?|<<=?|>>=?|==|!=|<=|>=|\+=|-=|\*=|/=|%=|&=|\|=|\^=|->|:=)
    | (?P<PUNCT>[^\s])
    """,
    re.VERBOSE,
)

_C_TOKEN_RE = re.compile(
    r"""
    (?P<COMMENT>/\*[\s\S]*?\*/|//[^\n]*)
    | (?P<STR>"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')
    | (?P<WS>\s+)
    | (?P<NUM>
        0[xXbB][0-9a-fA-F]+[uUlL]*
        | \d+(?:\.\d*)?(?:[eE][+-]?\d+)?[fFlLuU]*
        | \.\d+(?:[eE][+-]?\d+)?[fFlL]*
      )
    | (?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)
    | (?P<OP><<=|>>=|->|::|\+\+|--|<<|>>|<=|>=|==|!=|&&|\|\||\+=|-=|\*=|/=|%=|&=|\|=|\^=)
    | (?P<PUNCT>[^\s])
    """,
    re.VERBOSE,
)


@dataclass(frozen=True)
class SubmissionSnippet:
    submission_id: int
    user_id: int
    language: str
    source_code: str


@dataclass(frozen=True)
class PlagiarismPairResult:
    submission_a: int
    submission_b: int
    similarity: float


def tokenize(source_code: str, language: str) -> list[str]:
    """Normalize code to a token stream: strip comments/whitespace, map names->ID, literals->LIT."""
    if language == "python3":
        pattern = _PY_TOKEN_RE
        keywords = PYTHON_KEYWORDS
        text = source_code
    else:
        pattern = _C_TOKEN_RE
        keywords = C_FAMILY_KEYWORDS
        text = _C_BOILERPLATE_RE.sub("", source_code)

    tokens: list[str] = []
    for match in pattern.finditer(text):
        kind = match.lastgroup
        if kind in ("COMMENT", "WS"):
            continue
        if kind in ("STR", "NUM"):
            tokens.append("LIT")
        elif kind == "IDENT":
            word = match.group()
            tokens.append(word if word in keywords else "ID")
        else:
            tokens.append(match.group())
    return tokens


def _hash_gram(gram: tuple[str, ...]) -> int:
    digest = hashlib.blake2b("\x1f".join(gram).encode("utf-8"), digest_size=8).digest()
    return int.from_bytes(digest, "big")


def fingerprint(
    tokens: Sequence[str], *, k: int = DEFAULT_K, window: int = DEFAULT_WINDOW
) -> set[int]:
    """Compute winnowed k-gram fingerprint set (Schleimer, Wilkerson & Aiken 2003)."""
    if not tokens:
        return set()
    if len(tokens) < k:
        return {_hash_gram(tuple(tokens))}

    hashes = [_hash_gram(tuple(tokens[i : i + k])) for i in range(len(tokens) - k + 1)]
    if len(hashes) <= window:
        return set(hashes)

    selected: set[int] = set()
    for start in range(len(hashes) - window + 1):
        best_val = hashes[start]
        # Pick rightmost minimum on a tie, per the winnowing paper.
        for val in hashes[start + 1 : start + window]:
            if val <= best_val:
                best_val = val
        selected.add(best_val)
    return selected


def compute_similarity(fp_a: set[int], fp_b: set[int]) -> float:
    """Overlap coefficient: `|A ∩ B| / min(|A|, |B|)` (FEATURES §4 F11)."""
    denom = min(len(fp_a), len(fp_b))
    if denom == 0:
        return 0.0
    return min(1.0, max(0.0, len(fp_a & fp_b) / denom))


def find_plagiarism_pairs(
    snippets: Sequence[SubmissionSnippet],
    *,
    min_similarity: float = 0.5,
    k: int = DEFAULT_K,
    window: int = DEFAULT_WINDOW,
) -> list[PlagiarismPairResult]:
    """Compare every pair of different users with the same language; return pairs >= threshold."""
    by_lang: dict[str, list[tuple[SubmissionSnippet, set[int]]]] = defaultdict(list)
    for snippet in snippets:
        fp = fingerprint(tokenize(snippet.source_code, snippet.language), k=k, window=window)
        by_lang[snippet.language].append((snippet, fp))

    pairs: list[PlagiarismPairResult] = []
    for entries in by_lang.values():
        n = len(entries)
        for i in range(n):
            snip_a, fp_a = entries[i]
            for j in range(i + 1, n):
                snip_b, fp_b = entries[j]
                if snip_a.user_id == snip_b.user_id:
                    continue
                sim = compute_similarity(fp_a, fp_b)
                if sim >= min_similarity:
                    sub_a, sub_b = sorted((snip_a.submission_id, snip_b.submission_id))
                    pairs.append(PlagiarismPairResult(sub_a, sub_b, round(sim, 4)))

    pairs.sort(key=lambda p: (-p.similarity, p.submission_a, p.submission_b))
    return pairs
