"""How the test inputs are described: `@problem(...)` and helpers for random data.

Each problem has hand-written samples (the first tests, shown to students), a function that makes
one random input, small or full size, and optional edge cases. Everything is seeded, so the same
code always gives the same tests.
"""

from collections.abc import Callable
from dataclasses import dataclass, field
from random import Random

BILLION = 10**9
LOWER = "abcdefghijklmnopqrstuvwxyz"

Make = Callable[[Random, bool], str]  # (random, full size?) -> input


@dataclass
class Inputs:
    samples: list[str]
    make: Make
    edges: list[str] = field(default_factory=list)
    big: int = 2  # number of full-size tests


INPUTS: dict[str, Inputs] = {}


def problem(code: str, *samples: str, edges: list[str] | None = None, big: int = 2):
    def register(make: Make) -> Make:
        INPUTS[code] = Inputs(
            [s.strip("\n") + "\n" for s in samples],
            make,
            [s if s.endswith("\n") else s + "\n" for s in edges or []],
            big,
        )
        return make

    return register


# --- helpers ---


def text(*rows) -> str:
    """One line per argument; lists are joined with spaces."""
    return "".join(
        (row if isinstance(row, str) else " ".join(map(str, row))) + "\n"
        for row in rows
    )


def ints(r: Random, n: int, low: int, high: int) -> list[int]:
    return [r.randint(low, high) for _ in range(n)]


def pick(r: Random, big: bool, small: int, large: int, low: int = 1) -> int:
    """A size: exactly `large` for full-size tests, else random up to `small`."""
    return large if big else r.randint(low, small)


def word(r: Random, n: int, letters: str = LOWER) -> str:
    return "".join(r.choices(letters, k=n))


def span(r: Random, n: int) -> list[int]:
    return sorted(ints(r, 2, 1, n))


def pair(r: Random, n: int) -> list[int]:
    """Two different numbers from 1 to n."""
    a = r.randint(1, n)
    b = r.randint(1, n - 1)
    return [a, b + (b >= a)]


def tree(r: Random, n: int, shape: str | None = None) -> list[int]:
    """parent[i] for nodes 1..n of a tree with root 1; index 0 and 1 hold 0. Labels are mixed."""
    shape = shape or r.choice(("random", "chain", "star", "wide", "deep"))
    label = [1, *r.sample(range(2, n + 1), n - 1)]
    parent = [0] * (n + 1)
    for i in range(1, n):
        above = {
            "random": lambda i=i: r.randrange(i),
            "chain": lambda i=i: i - 1,
            "star": lambda: 0,
            "wide": lambda i=i: r.randrange(max(1, i // 50 + 1)),
            "deep": lambda i=i: r.randrange(max(0, i - 5), i),
        }[shape]()
        parent[label[i]] = label[above]
    return parent


def tree_edges(r: Random, n: int, shape: str | None = None) -> list[list[int]]:
    edges = [
        [a, p] if r.random() < 0.5 else [p, a]
        for a, p in enumerate(tree(r, n, shape))
        if p
    ]
    r.shuffle(edges)
    return edges


def boss_edges(r: Random, n: int, shape: str | None = None) -> list[list[int]]:
    edges = [[p, a] for a, p in enumerate(tree(r, n, shape)) if p]
    r.shuffle(edges)
    return edges


def brackets(r: Random, pairs: int) -> str:
    out, stack = [], []
    while pairs or stack:
        if pairs and (not stack or r.random() < 0.5):
            kind = r.randrange(3)
            out.append("([{"[kind])
            stack.append(")]}"[kind])
            pairs -= 1
        else:
            out.append(stack.pop())
    return "".join(out)


def grid(r: Random, n: int, m: int, chars: str, weights: list[int]) -> list[str]:
    return ["".join(r.choices(chars, weights, k=m)) for _ in range(n)]


def put(row: str, i: int, c: str) -> str:
    return row[:i] + c + row[i + 1 :]


def maze(r: Random, n: int, m: int, walls: int) -> str:
    rows = grid(r, n, m, "#.", [walls, 100 - walls])
    a, b = r.sample(range(n * m), 2)
    for cell, c in ((a, "S"), (b, "E")):
        rows[cell // m] = put(rows[cell // m], cell % m, c)
    return text([n, m], *rows)


SNAKE = [
    ("." * 500, "." * 499 + ".", "#" * 499 + ".", "." * 500, "." + "#" * 499)[i]
    for i in (0, 2, 3, 4)
] * 125


def weighted(r: Random, n: int, m: int, top: int) -> list[list[int]]:
    return [[*pair(r, n), r.randint(1, top)] for _ in range(m)] if n > 1 else []


def directed(r: Random, n: int, m: int, top: int) -> list[list[int]]:
    """Weighted roads with a cheap long way and expensive short cuts."""
    rows = [
        [i, i + 1, r.randint(1, max(1, top // 100))]
        for i in range(1, n)
        if len(range(i)) < m
    ]
    return (rows + weighted(r, n, m, top))[:m]


def acyclic(r: Random, n: int, m: int) -> list[list[int]]:
    place = r.sample(range(n + 1), n + 1)
    return (
        [sorted(pair(r, n), key=place.__getitem__) for _ in range(m)] if n > 1 else []
    )


PRIMES = [p for p in range(2, 1000) if all(p % d for d in range(2, int(p**0.5) + 1))]
