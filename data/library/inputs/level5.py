"""Test inputs of the problems of level 5."""

from .common import (
    BILLION,
    LOWER,
    acyclic,
    grid,
    ints,
    pair,
    pick,
    problem,
    span,
    text,
    tree,
    tree_edges,
    word,
)


@problem(
    "POINTS_IN_RECTANGLES",
    "4 2\n1 1\n2 5\n4 3\n4 3\n1 1 4 3\n0 4 9 9",
    edges=["1 1\n0 0\n0 0 0 0\n"],
    big=1,
)
def _(r, big):
    n, q = (15000, 14000) if big else (r.randint(1, 9), r.randint(1, 5))
    top = BILLION if big else 6
    rows = []
    for _ in range(q):
        (x1, x2), (y1, y2) = sorted(ints(r, 2, 0, top)), sorted(ints(r, 2, 0, top))
        rows.append([x1, y1, x2, y2])
    return text([n, q], *[ints(r, 2, 0, top) for _ in range(n)], *rows)


@problem(
    "SKYLINE",
    "3\n1 5 3\n3 8 4\n10 12 2",
    "2\n0 2 5\n2 4 5",
    edges=["1\n0 1000000000 1000000000", "2\n1 3 2\n1 3 2"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 7, 25000)
    top, high = (10**9, 10**9) if big else (15, 6)
    rows = []
    for _ in range(n):
        a = r.randint(0, top - 1)
        rows.append(
            [
                a,
                min(top, a + r.randint(1, top // (300 if big else 2))),
                r.randint(1, high),
            ]
        )
    return text([n], *rows)


@problem(
    "NESTED_RANGES",
    "4\n1 6\n2 4\n4 8\n3 6",
    "3\n1 5\n1 3\n3 5",
    edges=["1\n1 1000000000"],
    big=1,
)
def _(r, big):
    n, top = (30000, 10**9) if big else (r.randint(1, 8), 9)
    rows = {tuple(sorted(pair(r, top))) for _ in range(n)}
    rows = r.sample(sorted(rows), len(rows))
    return text([len(rows)], *rows)


@problem(
    "RECTANGLE_UNION",
    "2\n0 0 4 4\n2 2 6 6",
    "2\n0 0 1 1\n5 5 6 7",
    edges=[
        "1\n0 0 1000000 1000000\n",
        "3\n0 0 5 5\n1 1 2 2\n0 0 5 5\n",
        "2\n0 0 2 2\n2 0 4 2\n",
    ],
    big=1,
)
def _(r, big):
    n, top = pick(r, big, 6, 30000), 10**6 if big else 9
    widest = r.choice((3000, 10**6)) if big else 5
    rows = []
    for _ in range(n):
        x, y = ints(r, 2, 0, top - 1)
        rows.append(
            [
                x,
                y,
                min(top, x + r.randint(1, widest)),
                min(top, y + r.randint(1, widest)),
            ]
        )
    return text([n], *rows)


@problem(
    "STREET_CROSSINGS",
    "4\n0 2 6 2\n1 4 5 4\n3 0 3 4\n6 2 6 9",
    "2\n0 0 1 0\n0 5 1 5",
    edges=["1\n0 0 0 1000000\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 25000)
    top = 10**6 if big else 9
    rows, used = [], set()
    for _ in range(n):
        a, b = sorted(r.sample(range(top + 1), 2))
        c, kind = r.randint(0, top), r.randrange(2)
        if (c, kind) not in used:
            used.add((c, kind))
            rows.append([a, c, b, c] if kind else [c, a, c, b])
    return text([len(rows)], *rows)


@problem(
    "THICKEST_PILE",
    "4\n0 0 4 4\n2 2 6 6\n3 1 5 3\n4 4 8 8",
    "2\n0 0 2 2\n2 0 4 2",
    edges=["1\n0 0 1000000000 1000000000"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 25000)
    top = 10**9 if big else 9
    rows = []
    for _ in range(n):
        x, y = ints(r, 2, 0, top - 1)
        side = top // (5 if big else 2)
        rows.append(
            [x, y, min(top, x + r.randint(1, side)), min(top, y + r.randint(1, side))]
        )
    return text([n], *rows)


@problem(
    "AUTOCOMPLETE",
    "4 3\ncat\ncar\ncard\ndog\nca\ncard\nx",
    edges=["1 2\na\na\naa\n", "3 1\nab\nab\nab\nab\n"],
    big=1,
)
def _(r, big):
    n, q = (18000, 16000) if big else (r.randint(1, 8), r.randint(1, 6))
    letters, size = ("abcdef", 14) if big else ("ab", 4)
    words = [word(r, r.randint(1, size), letters) for _ in range(n)]
    asked = [
        r.choice(words)[: r.randint(1, size)] + word(r, r.random() < 0.2, letters)
        for _ in range(q)
    ]
    return text([n, q], *words, *asked)


@problem(
    "SHORT_NICKNAMES",
    "4\nanna\nanton\nben\nbea",
    "1\nlong",
    edges=[text([2], "a" * 49 + "b", "a" * 50)],
    big=2,
)
def _(r, big):
    names = []
    starts = set()
    for _ in range(4000 if big else r.randint(1, 8)):
        s = word(
            r,
            r.randint(8, 50) if big else r.randint(1, 6),
            "ab" if r.random() < 0.8 else "abc",
        )
        if s in starts or any(s[:k] in names for k in range(1, len(s) + 1)) and not big:
            continue
        if big and r.random() < 0.5 and names:
            s = names[-1][: r.randint(5, 40)] + word(r, 10, "abcxyz")
        names.append(s)
        starts |= {s[:k] for k in range(1, len(s) + 1)}
    names = sorted({s[:50] for s in names})
    names = [
        s
        for s, after in zip(names, [*names[1:], ""], strict=True)
        if not after.startswith(s)
    ]
    r.shuffle(names)
    return text([len(names)], *names)


@problem(
    "MAX_XOR_PAIR",
    "6\n3 10 5 25 2 8",
    "2\n7 7",
    edges=["2\n0 1000000000\n", text([1000], [5] * 1000)],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5, 2)
    return text([n], ints(r, n, 0, BILLION if big else 31))


@problem(
    "WORD_COMBINATIONS",
    "ababc\n4\nab\nabab\nc\ncb",
    "abc\n1\nab",
    edges=["a\n1\na", text("a" * 5000, [1000], *["a" * i for i in range(1, 1001)])],
    big=2,
)
def _(r, big):
    words = {
        word(r, r.randint(1, 9 if big else 3), "ab")
        for _ in range(600 if big else r.randint(1, 5))
    }
    s = word(r, 5000 if big else r.randint(1, 9), "ab")
    if big:
        words |= {s[i : i + r.randint(50, 900)] for i in ints(r, 300, 0, 4000)}
    return text(s, [len(words)], *r.sample(sorted(words), len(words)))


@problem(
    "BEST_XOR_RANGE",
    "4\n3 8 2 12",
    "2\n5 5",
    edges=["1\n0\n", "1\n1000000000\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text([n], ints(r, n, 0, BILLION if big else 40))


@problem(
    "XOR_BELOW",
    "4 5\n1 3 6 2",
    "3 0\n1 1 1",
    "3 1\n7 7 7",
    edges=[
        text([100000, 1], [5] * 100000),
        "1 1000000000\n0",
        text([40000, 1], [5] * 40000),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    top = r.choice((10**9, 10**5)) if big else 15
    return text([n, r.randint(0, top)], ints(r, n, 0, top))


@problem(
    "STEP_SUMS", "6 3\n1 2 3 4 5 6\n1 2\n2 3\n5 6", edges=["1 1\n-7\n1 1\n"], big=1
)
def _(r, big):
    n, q = (40000, 30000) if big else (r.randint(1, 10), r.randint(1, 6))
    top = BILLION if big else 9
    rows = [
        [r.randint(1, n), r.randint(1, 8 if big and r.random() < 0.6 else n)]
        for _ in range(q)
    ]
    return text([n, q], ints(r, n, -top, top), *rows)


@problem("DISTINCT_IN_RANGE", "5 3\n1 2 1 3 2\n1 3\n2 5\n4 4", "1 1\n8\n1 1", big=1)
def _(r, big):
    n, q = pick(r, big, 9, 50000), pick(r, big, 9, 50000)
    top = r.choice((300, BILLION)) if big else 4
    return text([n, q], ints(r, n, 1, top), *(span(r, n) for _ in range(q)))


@problem(
    "RANGE_POWER", "5 3\n1 2 1 1 3\n1 4\n2 2\n1 5", edges=["1 1\n100000\n1 1\n"], big=1
)
def _(r, big):
    n, q = (40000, 25000) if big else (r.randint(1, 9), r.randint(1, 6))
    values = ints(r, 300, 1, 10**5)
    return text(
        [n, q],
        r.choices(values, k=n) if big else ints(r, n, 1, 4),
        *[span(r, n) for _ in range(q)],
    )


@problem(
    "TRAMPOLINES", "5 4\n1 2 1 3 1\n2 1\n1 2 1\n2 1\n2 5", edges=["1 1\n1\n2 1"], big=2
)
def _(r, big):
    n, q = (50000, 40000) if big else (r.randint(1, 10), r.randint(1, 9))
    step = r.choice((1, 3)) if big else 4
    rows = [
        [1, r.randint(1, n), min(n, r.randint(1, step))]
        if r.random() < 0.5
        else [2, r.randint(1, max(1, n // 5))]
        for _ in range(q - 1)
    ]
    return text([n, q], [min(n, x) for x in ints(r, n, 1, step)], *rows, [2, 1])


@problem(
    "ADD_AND_COUNT",
    "5 4\n1 2 3 2 1\n2 1 5 2\n1 1 3 1\n2 1 5 2\n2 2 4 3",
    edges=[
        "1 7\n0\n"
        + "1 1 1 1000000000\n" * 4
        + "1 1 1 294967296\n2 1 1 0\n2 1 1 -294967296",
        "1 1\n0\n2 1 1 0",
        "1 5\n1000000000\n1 1 1 1000000000\n1 1 1 1000000000\n1 1 1 1000000000\n2 1 1 1000000000\n2 1 1 -1000000000",
    ],
    big=2,
)
def _(r, big):
    n, q = (30000, 30000) if big else (r.randint(1, 9), r.randint(1, 9))
    step = 2 if big else 3
    return text(
        [n, q],
        ints(r, n, 0, step),
        *[
            [1 + (r.random() < 0.5), *span(r, n), r.randint(-step, step)]
            for _ in range(q - 1)
        ],
        [2, 1, n, r.randint(0, step)],
    )


@problem(
    "MODE_IN_RANGE", "7 3\n1 2 1 3 2 2 1\n1 3\n2 6\n4 4", edges=["1 1\n0\n1 1"], big=2
)
def _(r, big):
    n, q = (50000, 40000) if big else (r.randint(1, 10), r.randint(1, 6))
    return text(
        [n, q],
        ints(r, n, 0, r.choice((10, 1000)) if big else 3),
        *[span(r, n) for _ in range(q)],
    )


@problem(
    "FARTHEST_HOUSE",
    "5\n1 2\n2 3\n2 4\n4 5",
    edges=["1\n", "2\n2 1\n", "4\n1 2\n1 3\n1 4\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 28000)
    return text([n], *tree_edges(r, n))


@problem(
    "CHOOSE_CAPITAL",
    "4\n2 1\n2 3\n4 3",
    "3\n1 2\n1 3",
    edges=["1", text([20000], *[[i + 1, i] for i in range(1, 20000)])],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    return text([n], *tree_edges(r, n, "random" if big else None))


@problem(
    "WITHIN_K_STEPS",
    "6 2\n1 2\n2 3\n3 4\n3 5\n5 6",
    "1 5",
    edges=["2 0\n1 2", text([20000, 20], *[[i, i + 1] for i in range(1, 20000)])],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 35000)
    return text(
        [n, r.randint(0, 20 if big else 5)],
        *tree_edges(r, n, r.choice(("random", "deep")) if big else None),
    )


@problem("SUM_OF_DISTANCES", "5\n1 2\n1 3\n3 4\n3 5", "1", edges=["2\n2 1\n"], big=1)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text(
        [n], *tree_edges(r, n, r.choice(("chain", "random", "deep")) if big else None)
    )


@problem(
    "PAINT_TREE",
    "3 100\n1 2\n2 3",
    edges=["1 2\n", "2 1000000000\n1 2\n", "5 1000\n1 2\n1 3\n1 4\n1 5\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 22000)
    return text([n, r.randint(2, BILLION if big else 200)], *tree_edges(r, n))


@problem(
    "BUILD_FROM_ANYWHERE",
    "4\n1 2\n2 3\n2 4",
    "1",
    edges=["2\n2 1", text([20000], *[[1, i] for i in range(2, 20001)])],
    big=1,
)
def _(r, big):
    n = pick(r, big, 7, 40000)
    return text([n], *tree_edges(r, n, r.choice(("random", "deep")) if big else None))


@problem(
    "COUSINS",
    "6 3\n1 1 2 2 3\n4 1\n4 2\n1 1",
    edges=["2 1\n1\n2 1\n", "3 1\n1 1\n2 1\n"],
    big=2,
)
def _(r, big):
    n, q = (25000, 20000) if big else (r.randint(2, 10), r.randint(1, 8))
    return text(
        [n, q],
        tree(r, n, "random" if big else None)[2:],
        *[[r.randint(1, n), r.randint(1, 6 if big else min(3, n))] for _ in range(q)],
    )


@problem(
    "POUR_THE_BOXES",
    "5 4\n1 2 1 3 2\n1 2\n3 2\n2 5\n2 4",
    edges=[
        "2 1\n7 7\n1 2",
        text([30000, 29999], range(1, 30001), *[[i, i + 1] for i in range(1, 30000)]),
    ],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 35000, 2), pick(r, big, 9, 40000)
    return text(
        [n, q],
        ints(r, n, 1, r.choice((2000, BILLION)) if big else 5),
        *[pair(r, n) for _ in range(q)],
    )


@problem(
    "RANK_IN_CLUB",
    "5 6\n3 5 1 2 4\n1 1 2\n2 1 1\n2 1 3\n1 3 4\n1 4 1\n2 3 4",
    edges=["1 1\n1\n2 1 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 35000), pick(r, big, 10, 45000)
    return text(
        [n, q],
        r.sample(range(1, n + 1), n),
        *[
            [1, *ints(r, 2, 1, n)]
            if r.random() < 0.6
            else [2, r.randint(1, n), r.randint(1, 10 if big else 4)]
            for _ in range(q - 1)
        ],
        [2, 1, 1],
    )


@problem("SUBTREE_COLORS", "5\n2 3 2 2 1\n1 2\n1 3\n3 4\n3 5", "1\n9", big=1)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text(
        [n],
        ints(r, n, 1, r.choice((50, 10**6)) if big else 4),
        *tree_edges(r, n, r.choice(("deep", "random")) if big else None),
    )


@problem(
    "MAIN_COLORS",
    "4\n1 2 3 4\n1 2\n2 3\n2 4",
    "5\n1 2 2 1 1\n1 2\n1 3\n3 4\n3 5",
    edges=[
        "1\n1\n",
        text(
            [10**5], list(range(1, 10**5 + 1)), *[[1, i] for i in range(2, 10**5 + 1)]
        ),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 25000)
    return text(
        [n],
        ints(r, n, 1, r.choice((n, max(1, n // 100))) if big else min(n, 4)),
        *tree_edges(r, n),
    )


@problem(
    "CLOSEST_IN_SUBTREE",
    "5\n10 3 7 20 8\n1 1 2 2",
    "1\n5\n",
    edges=["2\n0 1000000000\n1"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    return text(
        [n],
        ints(r, n, 0, BILLION if big else 40),
        tree(r, n, r.choice(("random", "deep")) if big else None)[2:],
    )


@problem(
    "FIRST_BLACK_ABOVE",
    "5 6\n1 2\n1 3\n3 4\n3 5\n2 5\n1 5\n2 5\n1 3\n2 5\n2 2",
    edges=["1 1\n2 1", "1 3\n1 1\n1 1\n2 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 40000), pick(r, big, 10, 45000)
    return text(
        [n, q],
        *tree_edges(r, n, r.choice(("random", "deep")) if big else None),
        *[[r.choice((1, 2)), r.randint(n // 2 if big else 1, n)] for _ in range(q - 1)],
        [2, n],
    )


@problem(
    "PATH_MAX_UPDATE",
    "5 4\n2 4 1 3 9\n1 2\n1 3\n3 4\n3 5\n2 2 4\n1 1 7\n2 2 4\n2 5 5",
    "1 1\n6\n2 1 1",
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 50000), pick(r, big, 9, 50000)
    top = 10**6 if big else 20
    rows = [
        [2, *ints(r, 2, 1, n)]
        if r.random() < 0.5
        else [1, r.randint(1, n), r.randint(1, top)]
        for _ in range(q - 1)
    ]
    return text(
        [n, q],
        ints(r, n, 1, top),
        *tree_edges(r, n, r.choice(("deep", "random", "chain")) if big else None),
        *rows,
        [2, *ints(r, 2, 1, n)],
    )


@problem(
    "PATH_ADD_QUERY",
    "4 4\n1 2\n2 3\n2 4\n1 1 3 5\n2 3 4\n1 4 4 2\n2 4 1",
    edges=["1 2\n1 1 1 7\n2 1 1\n"],
    big=2,
)
def _(r, big):
    n, q = (16000, 16000) if big else (r.randint(1, 8), r.randint(1, 8))
    rows = []
    for _ in range(q - 1):
        a, b = ints(r, 2, 1, n)
        rows.append(
            [1, a, b, r.randint(1, 10**6 if big else 9)]
            if r.random() < 0.5
            else [2, a, b]
        )
    return text([n, q], *tree_edges(r, n), *rows, [2, r.randint(1, n), 1])


@problem(
    "COLOR_RUNS_ON_PATH",
    "5 4\n1 1 2 2 1\n1 2\n2 3\n3 4\n2 5\n2 1 4\n2 5 4\n1 3 1\n2 1 4",
    edges=["1 1\n1\n2 1 1"],
    big=2,
)
def _(r, big):
    n, q = (30000, 30000) if big else (r.randint(1, 9), r.randint(1, 8))
    top = 2 if r.random() < 0.6 else 4
    return text(
        [n, q],
        ints(r, n, 1, top),
        *tree_edges(r, n, r.choice(("random", "deep")) if big else None),
        *[
            [1, r.randint(1, n), r.randint(1, top)]
            if r.random() < 0.5
            else [2, *ints(r, 2, 1, n)]
            for _ in range(q - 1)
        ],
        [2, 1, n],
    )


@problem(
    "PATH_AND_SUBTREE",
    "5 5\n1 2\n2 3\n2 4\n1 5\n1 3 4 10\n2 2\n1 5 3 1\n2 1\n2 3",
    edges=["1 2\n1 1 1 1000000\n2 1"],
    big=2,
)
def _(r, big):
    n, q = (30000, 30000) if big else (r.randint(1, 9), r.randint(1, 8))
    top = 10**6 if big else 9
    return text(
        [n, q],
        *tree_edges(r, n, r.choice(("random", "deep")) if big else None),
        *[
            [1, *ints(r, 2, 1, n), r.randint(1, top)]
            if r.random() < 0.6
            else [2, r.randint(1, n)]
            for _ in range(q - 1)
        ],
        [2, 1],
    )


@problem(
    "TELL_EVERYONE",
    "5 5\n1 2\n2 1\n3 2\n3 4\n4 3",
    "3 1\n1 2",
    edges=["1 1\n1 1"],
    big=2,
)
def _(r, big):
    n, m = (40000, 40000) if big else (r.randint(1, 7), r.randint(1, 9))
    return text([n, m], *[ints(r, 2, 1, n) for _ in range(m)])


@problem(
    "CHECKPOINTS",
    "5 5\n3 2 2 5 5\n1 2\n2 3\n3 1\n3 4\n4 5",
    "2 2\n1 1\n1 2\n2 1",
    edges=["1 0\n0", "2 2\n0 0\n1 2\n2 1"],
    big=2,
)
def _(r, big):
    n, m = (35000, 40000) if big else (r.randint(1, 8), r.randint(0, 12))
    return text(
        [n, m],
        ints(r, n, 0, r.choice((3, BILLION)) if big else 2),
        *[ints(r, 2, 1, n) for _ in range(m)],
    )


@problem(
    "STRONG_COMPONENTS",
    "5 5\n1 2\n2 3\n3 1\n3 4\n4 5",
    "2 1\n1 2",
    edges=[
        "1 0\n",
        text([50000, 50000], *([i, i % 50000 + 1] for i in range(1, 50001))),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 50000), pick(r, big, 12, r.choice((60000, 50000)), 0)
    rows = [pair(r, n) for _ in range(m)] if n > 1 else []
    return text([n, len(rows)], *rows)


@problem(
    "COLLECT_COINS",
    "4 4\n4 5 2 7\n1 2\n2 1\n1 3\n2 4",
    "2 1\n3 9\n1 1",
    edges=["1 1\n5\n1 1\n"],
    big=2,
)
def _(r, big):
    n, m = (20000, 28000) if big else (r.randint(1, 7), r.randint(1, 10))
    rows = [ints(r, 2, 1, n) for _ in range(m)]
    if big:
        rows = [[a, max(1, min(n, a + r.randint(-3, 9)))] for a, _ in rows]
    return text([n, m], ints(r, n, 1, BILLION if big else 9), *rows)


@problem(
    "NEW_FLIGHTS",
    "4 3\n1 2\n1 3\n3 4",
    "3 3\n1 2\n2 3\n3 1",
    edges=["1 0\n", "3 0\n", "2 1\n1 2\n"],
    big=2,
)
def _(r, big):
    n, m = (20000, 24000) if big else (r.randint(1, 5), r.randint(1, 7))
    return text([n, m], *[ints(r, 2, 1, n) for _ in range(m)])


@problem(
    "WISHES",
    "3 2\n+ 1 + 2\n- 1 + 2\n- 2 + 1",
    "4 2\n+ 1 + 2\n+ 1 - 2\n- 1 + 2\n- 1 - 2",
    edges=["1 1\n+ 1 + 1", "2 1\n+ 1 + 1\n- 1 - 1"],
    big=2,
)
def _(r, big):
    m = pick(r, big, 5, 40000)
    n = r.randint(int(m * 0.9), int(m * 1.02)) if big else r.randint(1, 9)
    return text(
        [n, m],
        *[
            [r.choice("+-"), r.randint(1, m), r.choice("+-"), r.randint(1, m)]
            for _ in range(n)
        ],
    )


@problem(
    "KEY_STATIONS",
    "5 5\n1 2\n2 3\n3 1\n3 4\n4 5",
    "3 3\n1 2\n2 3\n1 3",
    edges=["2 1\n1 2\n", "2 2\n1 2\n2 1\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 20000, 2)
    rows = tree_edges(r, n)
    rows += [
        pair(r, n) if not big else [a := r.randint(1, n - 1), a + 1]
        for _ in range(r.randint(0, 9000 if big else 4))
    ]
    r.shuffle(rows)
    return text([n, len(rows)], *rows)


@problem(
    "SAFE_REGIONS",
    "6 7 4\n1 2\n2 3\n3 1\n3 4\n4 5\n5 6\n6 4\n1 3\n1 4\n5 6\n2 2",
    "2 2 1\n1 2\n1 2\n1 2",
    edges=["1 0 1\n1 1", "2 1 2\n1 2\n1 2\n2 1"],
    big=1,
)
def _(r, big):
    n, m, q = (35000, 42000, 25000) if big else (r.randint(1, 7), r.randint(0, 9), 4)
    rows = [pair(r, n) for _ in range(m)] if n > 1 else []
    if big:
        rows = [
            [a, min(n, max(1, a + d))]
            for a, d in zip(
                ints(r, m, 1, n), r.choices((-3, -2, -1, 1, 2, 3), k=m), strict=True
            )
        ]
        rows = [row for row in rows if row[0] != row[1]]
    return text(
        [n, len(rows), q],
        *rows,
        *[(a := r.randint(1, n), min(n, a + r.randint(0, 9))) for _ in range(q)],
    )


@problem(
    "BRIDGES",
    "5 5\n1 2\n2 3\n3 1\n3 4\n4 5",
    "2 2\n1 2\n1 2",
    edges=[
        "1 0\n",
        "4 2\n1 2\n3 4\n",
        text([50000, 49999], *([i, i + 1] for i in range(1, 50000))),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 50000), pick(r, big, 9, r.choice((50000, 70000)), 0)
    rows = [pair(r, n) for _ in range(m)] if n > 1 else []
    return text([n, len(rows)], *rows)


@problem(
    "NO_WEAK_ROADS",
    "5 4\n1 2\n1 3\n1 4\n1 5",
    "3 3\n1 2\n2 3\n3 1",
    edges=["2 1\n1 2", "2 2\n1 2\n2 1"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 6, 30000, 2)
    rows = tree_edges(r, n, "random" if big else None)
    rows += [pair(r, n) for _ in range(r.randint(0, 9000) if big else r.randint(0, 2))]
    r.shuffle(rows)
    return text([n, len(rows)], *rows)


@problem(
    "WEAK_ROADS_BETWEEN",
    "6 6 3\n1 2\n2 3\n3 1\n3 4\n4 5\n4 6\n1 5\n1 2\n6 5",
    edges=["2 1 1\n1 2\n1 1", "2 2 1\n1 2\n2 1\n1 2"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 30000, 2), pick(r, big, 5, 25000)
    rows = tree_edges(r, n, r.choice(("random", "deep")) if big else None)
    rows += [pair(r, n) for _ in range(r.randint(0, 3))]
    if big:
        rows += [(a, a + 1) for a in ints(r, 9000, 1, n - 1)]
    r.shuffle(rows)
    return text([n, len(rows), q], *rows, *[ints(r, 2, 1, n) for _ in range(q)])


@problem(
    "PLACE_ROOKS",
    "3 3\n.##\n..#\n.##",
    "2 3\n...\n...",
    edges=[
        "1 1\n#\n",
        text([300, 300], *["#" * i + "." + "#" * (299 - i) for i in range(300)]),
    ],
)
def _(r, big):
    n, m = (300, 290) if big else ints(r, 2, 1, 6)
    return text([n, m], *grid(r, n, m, ".#", [1, 120] if big else [1, 2]))


@problem(
    "EVERYONE_IN_TIME",
    "3\n4 1 9\n2 3 7\n8 5 6",
    "2\n1 9\n9 9",
    edges=["1\n1000000000"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 6, 200)
    return text(
        [n], *[ints(r, n, 1, r.choice((50, BILLION)) if big else 15) for _ in range(n)]
    )


@problem(
    "BIPARTITE_MATCHING",
    "3 3 4\n1 1\n1 2\n2 1\n3 3",
    "2 2 2\n1 1\n2 1",
    edges=[
        "1 1 0\n",
        text(
            [500, 500, 999],
            *([i, i] for i in range(1, 501)),
            *([i, i + 1] for i in range(1, 500)),
        ),
    ],
    big=3,
)
def _(r, big):
    n, m = (500, 500) if big else ints(r, 2, 1, 6)
    k = r.choice((700, 1500, 20000)) if big else r.randint(0, 12)
    return text([n, m, k], *([r.randint(1, n), r.randint(1, m)] for _ in range(k)))


@problem(
    "BOARD_DOMINOES",
    "3 3\n...\n.#.\n...",
    "2 2\n.#\n#.",
    edges=["1 1\n.\n", "1 5\n.....\n", text([100, 100], *["." * 100] * 100)],
)
def _(r, big):
    n, m = (100, 97) if big else ints(r, 2, 1, 4)
    return text([n, m], *grid(r, n, m, ".#", [3, 1]))


@problem(
    "FEWEST_GUIDES",
    "5 4\n1 2\n2 3\n1 4\n4 5",
    "4 3\n1 2\n1 3\n1 4",
    edges=["1 0", "500 0"],
    big=3,
)
def _(r, big):
    n, m = (
        (500, r.choice((700, 1200, 9000)))
        if big
        else (r.randint(1, 6), r.randint(0, 9))
    )
    rows = acyclic(r, n, m)
    return text([n, len(rows)], *rows)


@problem(
    "CHEAPEST_ASSIGNMENT",
    "3\n9 2 7\n6 4 3\n5 8 1",
    "2\n1 2\n1 5",
    edges=["1\n0", text([200], *[[BILLION] * 200] * 200)],
    big=2,
)
def _(r, big):
    n = pick(r, big, 6, 200)
    return text([n], *[ints(r, n, 0, BILLION if big else 15) for _ in range(n)])


@problem(
    "WITHOUT_13",
    "3\n1 20\n130 140\n13 13",
    edges=[
        "2\n1 1000000000000000000\n999999999999999999 1000000000000000000",
        "1\n1 1",
    ],
    big=2,
)
def _(r, big):
    t, top = (1000, 10**18) if big else (r.randint(1, 4), 20000)
    return text([t], *[sorted(ints(r, 2, 1, top)) for _ in range(t)])


@problem(
    "COUNT_DIGIT",
    "13 1",
    "20 0",
    edges=[
        "1 0\n",
        "9 9\n",
        "10 0\n",
        "10000000000000000 0\n",
        "9999999999999999 7\n",
        "100 1\n",
    ],
)
def _(r, big):
    return text([r.randint(1, 10**16 if big else 3000), r.randint(0, 9)])


@problem(
    "DIGIT_SUM_MULTIPLE",
    "30\n4",
    "1000\n9",
    edges=["1\n1", "1\n100", "9" * 2999 + "\n1", "1" + "0" * 2999 + "\n100"],
    big=2,
)
def _(r, big):
    if big:
        k = "7" + word(r, 2999, "0123456789")
    else:
        k = r.choice((r.randint(1, 99999), r.randint(1, 10**30)))
    return text([k], [r.randint(1, 100 if big else 20)])


@problem(
    "DIGIT_SUM_COUNT",
    "1 100 5",
    "10 20 11",
    edges=[
        "0 0 0\n",
        "0 1000000000000000000 162\n",
        "0 1000000000000000000 81\n",
        "1000000000000000000 1000000000000000000 1\n",
        "0 9 200\n",
    ],
    big=4,
)
def _(r, big):
    a, b = sorted(ints(r, 2, 0, 10**18 if big else 3000))
    return text([a, b, r.randint(40, 120) if big else r.randint(0, 28)])


@problem(
    "NO_EQUAL_NEIGHBOURS",
    "123 321",
    "0 9",
    edges=[
        "0 0\n",
        "11 11\n",
        "0 1000000000000000000\n",
        "1000000000000000000 1000000000000000000\n",
        "99 101\n",
    ],
)
def _(r, big):
    return text(sorted(ints(r, 2, 0, 10**18 if big else 3000)))


@problem(
    "SHARED_BY_DIGITS",
    "3\n1 9\n12 15\n100 130",
    edges=["1\n999999999999990000 1000000000000000000", "1\n1 1"],
    big=2,
)
def _(r, big):
    t, top = (100, 10**18) if big else (r.randint(1, 4), 50000)
    return text([t], *[sorted(ints(r, 2, 1, top)) for _ in range(t)])


@problem(
    "FIBONACCI",
    "10",
    "0",
    edges=["1\n", "2\n", "44\n", "45\n", "1000000000000000000\n"],
    big=3,
)
def _(r, big):
    return text([r.randint(0, 10**18 if big else 90)])


@problem(
    "STAIRS_FAR",
    "5 2\n1 2",
    "3 1\n2",
    edges=[
        "1 1\n1\n",
        "1000000000000000000 1\n1\n",
        text([10**18, 30], list(range(1, 31))),
        "30 1\n30\n",
    ],
)
def _(r, big):
    k = 30 if big and r.random() < 0.5 else r.randint(1, 6)
    return text(
        [r.randint(1, 10**18 if big else 60), k],
        r.sample(range(1, 31 if big else 10), k),
    )


@problem(
    "LINEAR_RECURRENCE",
    "2 6\n1 1\n1 1",
    "3 5\n1 2 3\n1 0 2",
    "3 2\n4 5 6\n1 1 1",
    edges=["1 1000000000000000000\n3\n2", "1 1\n1000000000\n5"],
    big=2,
)
def _(r, big):
    k = pick(r, big, 5, 40)
    top = BILLION if big else 5
    return text(
        [k, r.randint(1, 10**18 if big else 30)], ints(r, k, 0, top), ints(r, k, 0, top)
    )


@problem(
    "EXACTLY_K_ROADS",
    "3 4 3\n1 2 1\n2 1 1\n2 3 5\n1 3 2",
    "2 1 2\n1 2 4",
    edges=["1 1 1000000000\n1 1 1000000000", "60 1 1000000000\n1 60 1"],
    big=3,
)
def _(r, big):
    n, m, k = (
        (60, r.choice((130, 1500)), r.randint(10**8, 10**9))
        if big
        else (r.randint(1, 5), r.randint(1, 9), r.randint(1, 12))
    )
    return text(
        [n, m, k],
        *[[*ints(r, 2, 1, n), r.randint(1, BILLION if big else 9)] for _ in range(m)],
    )


@problem(
    "WALKS_OF_LENGTH",
    "3 4 4\n1 2\n2 1\n2 3\n3 2",
    "2 1 2\n1 2",
    edges=["1 0 5\n", "1 2 1000000000000000000\n1 1\n1 1\n"],
)
def _(r, big):
    n, m = (60, 1000) if big else (r.randint(1, 5), r.randint(1, 10))
    return text(
        [n, m, r.randint(1, 10**18 if big else 12)],
        *[ints(r, 2, 1, n) for _ in range(m)],
    )


@problem(
    "DOMINO_WALL",
    "2 3",
    "3 4",
    "3 3",
    edges=[
        "1 1",
        "5 1000000000000000000",
        "4 999999999999999999",
        "1 1000000000000000000",
        "5 6",
    ],
    big=3,
)
def _(r, big):
    return text(
        [r.randint(1, 5), r.randint(10**17, 10**18) if big else r.randint(1, 30)]
    )


@problem(
    "EVEN_COLORS",
    "6\n1 2 2 1 3 3",
    "3\n4 4 4",
    edges=["1\n5\n", "4\n1 2 1 2\n", text([10**5], [7] * 10**5)],
    big=1,
)
def _(r, big):
    n = pick(r, big, 11, 50000)
    return text([n], ints(r, n, 1, 12 if big else 3))


@problem(
    "EQUAL_LETTER_COUNTS",
    "2\nabba",
    "3\nabcab",
    "2\naaa",
    edges=["1\na", "1\n" + "a" * 100000, "26\nabcdefghijklmnopqrstuvwxyz"],
    big=2,
)
def _(r, big):
    k = r.choice((2, 5, 26)) if big else r.randint(1, 3)
    return text([k], word(r, 100000 if big else r.randint(1, 14), LOWER[:k]))


@problem(
    "SAME_SET",
    "7 3\n1 2 3 2 1 3 3\n1 4 3\n1 5 2\n3 6 2",
    "2 1\n2 2\n1 2 1",
    edges=["8 2\n1 4 2 3 1 1 2 2\n1 3 2\n5 7 2\n"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 50000), pick(r, big, 9, 50000)
    period = r.choice((7, 500)) if big else 3
    base = ints(r, period, 1, BILLION if big else 4)
    row = [base[i % period] for i in range(n)]
    if big:
        for i in ints(r, 5, 0, n - 1):
            row[i] = r.randint(1, BILLION)
    rows = []
    for _ in range(q):
        k = (
            min(n, period * r.randint(1, max(1, n // period // 3)))
            if r.random() < 0.6
            else r.randint(1, n)
        )
        rows.append([*ints(r, 2, 1, n - k + 1), k])
    return text([n, q], row, *rows)


@problem(
    "PERMUTATION_RANGES",
    "5 3\n2 1 3 1 2\n1 3\n3 5\n1 4",
    edges=["1 1\n1\n1 1\n", "2 2\n2 2\n1 2\n1 1\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 25000)
    a, rows = [], []
    while len(a) < n:
        size = r.randint(1, 60 if big else 4)
        rows.append([len(a) + 1, len(a) + size])
        a += r.sample(range(1, size + 1), size)
        if r.random() < 0.3:
            a[-1] = r.randint(1, size)
    rows = [row for row in rows if row[1] <= n]
    rows += [
        sorted((i := r.randint(1, n), min(n, i + r.randint(0, 5))))
        for _ in range(20000 if big else 5)
    ]
    return text([n, len(rows)], [min(x, n) for x in a[:n]], *rows)


@problem(
    "EXACTLY_THREE_EACH",
    "9\n1 1 1 2 2 2 1 1 1",
    "7\n1 2 1 2 1 2 2",
    edges=[
        text([200000], [x // 3 + 1 for x in range(200000)]),
        "1\n1",
        "4\n7 7 7 7",
        text([60000], [x for i in range(20000) for x in [i + 1] * 3]),
    ],
    big=2,
)
def _(r, big):
    a = []
    while len(a) < (60000 if big else 12):
        part = [r.randint(1, BILLION if big else 4) for _ in range(r.randint(1, 4))] * 3
        r.shuffle(part)
        a += part + ([1] if r.random() < 0.1 else [])
    a = a if big else a[: r.randint(1, 12)]
    return text([len(a)], a)


@problem(
    "SUBTREE_SHAPES",
    "7\n1 1 2 2 3 3",
    "4\n1 2 3",
    edges=["1\n\n", text([50000], range(1, 50000)), text([50000], [1] * 49999)],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 90000)
    return text([n], tree(r, n, "random" if big else None)[2:])


@problem(
    "MUCH_LARGER_BEFORE",
    "5\n9 4 3 1 2",
    "3\n2 1 1",
    edges=[
        text([100000], [BILLION] * 50000 + [1] * 50000),
        "1\n5",
        "2\n1000000000 499999999",
        text([50000], range(50000, 0, -1)),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 45000)
    return text([n], ints(r, n, 1, BILLION if big else 15))


@problem(
    "POWERS_TOGETHER",
    "4\n2 5 100\n3 4 7\n1 10 6\n0 3 5",
    edges=[
        "3\n1000000000 1000000000000000000 999999999\n1 1000000000000000000 1000000000\n5 1 1"
    ],
    big=2,
)
def _(r, big):
    t = pick(r, big, 6, 1000)
    return text(
        [t],
        *[
            [
                r.randint(0, BILLION if big else 9),
                r.randint(1, 10**18 if big else 20),
                r.randint(1, BILLION if big else 50),
            ]
            for _ in range(t)
        ],
    )


@problem(
    "CLOSEST_PAIR",
    "4\n0 0\n5 5\n1 2\n6 8",
    "2\n3 3\n3 3",
    edges=[
        "2\n-1000000000 -1000000000\n1000000000 1000000000\n",
        text([50000], *([0, 7 * i] for i in range(50000))),
    ],
    big=1,
)
def _(r, big):
    n, top = pick(r, big, 9, 50000, 2), r.choice((10**6, BILLION)) if big else 12
    return text([n], *(ints(r, 2, -top, top) for _ in range(n)))


@problem(
    "SUMS_BETWEEN",
    "4 2 5\n1 3 -2 4",
    "3 0 0\n0 0 0",
    edges=["1 5 5\n5\n", "1 -100000000000000 100000000000000\n-1000000000\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    top = BILLION if big else 9
    limits = sorted(ints(r, 2, -(10**11) if big else -12, 10**11 if big else 12))
    return text([n, *limits], ints(r, n, -top, top))


@problem(
    "MAX_TIMES_MIN",
    "3\n2 1 3",
    "4\n5 5 5 5",
    edges=["1\n1000000000", text([50000], range(50000))],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 45000)
    return text([n], ints(r, n, 0, BILLION if big else 9))


@problem(
    "TWO_CIRCLES",
    "5\n0 0 5 8 0 5\n0 0 5 10 0 5\n0 0 5 2 0 1\n1 1 3 1 1 3\n0 0 5 3 0 2",
    edges=[
        "2\n-1000000000 -1000000000 1000000000 1000000000 1000000000 1000000000\n-1000000000 0 1000000000 1000000000 0 1000000000"
    ],
    big=2,
)
def _(r, big):
    t = pick(r, big, 8, 1000)
    rows = []
    for _ in range(t):
        if big:
            k = r.randint(1, 10**8)
            a, b, c = r.choice(((3, 4, 5), (5, 12, 13), (8, 15, 17)))
            k = min(k, 10**8 // 2)
            s = r.randint(1, c * k - 1)
            rows.append(
                [0, 0, min(BILLION, c * k - s + r.randint(0, 1)), a * k, -b * k, s]
            )
        else:
            rows.append(
                [
                    *ints(r, 2, -4, 4),
                    r.randint(1, 5),
                    *ints(r, 2, -4, 4),
                    r.randint(1, 5),
                ]
            )
    return text([t], *rows)


@problem(
    "POLYGON_AREA",
    "4\n0 0\n4 0\n4 3\n0 3",
    "3\n0 0\n1 3\n2 1",
    edges=[
        "4\n-1000000000 -1000000000\n1000000000 -1000000000\n1000000000 1000000000\n-1000000000 1000000000\n",
        "3\n0 0\n1 1\n2 2\n",
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 30000, 3)
    top = BILLION if big else 9
    lower = sorted({r.randint(-top, top) for _ in range(n // 2 + 1)})
    upper = sorted({r.randint(-top, top) for _ in range(n // 2 + 1)}, reverse=True)
    points = [[x, r.randint(-top, -1)] for x in lower] + [
        [x, r.randint(1, top)] for x in upper
    ]
    if len(points) < 3:
        points = [[0, 0], [5, 1], [2, 7]]
    if r.random() < 0.5:
        points.reverse()
    return text([len(points)], *points)


@problem(
    "SEGMENTS_MEET",
    "3\n0 0 4 4 0 4 4 0\n0 0 1 1 2 2 3 3\n0 0 4 0 2 0 2 5",
    edges=[
        "3\n0 0 2 2 1 1 3 3\n0 0 1 0 0 1 1 1\n-1000000000 -1000000000 1000000000 1000000000 -1000000000 1000000000 1000000000 -1000000000\n"
    ],
    big=1,
)
def _(r, big):
    t = pick(r, big, 8, 9000)
    rows = []
    for _ in range(t):
        top = BILLION if big and r.random() < 0.5 else 5
        while True:
            p = ints(r, 8, -top, top)
            if p[:2] != p[2:4] and p[4:6] != p[6:]:
                break
        rows.append(p)
    return text([t], *rows)


@problem(
    "LATTICE_POINTS",
    "4\n0 0\n4 0\n4 3\n0 3",
    "3\n0 0\n5 0\n0 5",
    edges=[
        "4\n-1000000000 -1000000000\n1000000000 -1000000000\n1000000000 1000000000\n-1000000000 1000000000",
        "3\n0 0\n1 0\n0 1",
    ],
    big=2,
)
def _(r, big):
    n, top = (30000, BILLION) if big else (r.randint(3, 8), 9)
    xs = sorted(r.sample(range(-top, top + 1), n))
    first, last = [xs[0], r.randint(-top, top)], [xs[-1], r.randint(-top, top)]
    upper, lower = [], []
    for x in xs[1:-1]:
        height = first[1] + (last[1] - first[1]) * (x - first[0]) // (
            last[0] - first[0]
        )
        if r.random() < 0.5 and height + 1 <= top:
            upper.append([x, r.randint(height + 1, top)])
        elif height - 1 >= -top:
            lower.append([x, r.randint(-top, height - 1)])
    if not upper and not lower:
        first, last, upper = [0, 0], [3, 0], [[1, 2]]
    corners = [first, *lower, last, *upper[::-1]]
    return text([len(corners)], *corners)


@problem(
    "CONVEX_HULL",
    "6\n0 0\n4 0\n4 4\n0 4\n2 2\n2 0",
    "3\n0 0\n1 0\n0 1",
    edges=[
        text(
            [4],
            [-BILLION, -BILLION],
            [BILLION, -BILLION],
            [BILLION, BILLION],
            [-BILLION, BILLION],
        )
    ],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000, 3)
    round_shape = big and r.random() < 0.5
    top = r.choice((400, 10**6)) if big else 6
    points = {(0, 0), (top, 0), (0, top)}
    while len(points) < n:
        x, y = ints(r, 2, -top, top)
        if not round_shape or x * x + y * y <= top * top:
            points.add((x, y))
    return text([n], *r.sample(sorted(points), n))


@problem(
    "INSIDE_POLYGON",
    "4 3\n0 0\n4 0\n4 4\n0 4\n2 2\n4 1\n5 5",
    edges=["5 4\n0 0\n4 4\n8 0\n8 8\n0 8\n4 4\n4 3\n4 5\n0 4\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 990, 3)
    top = BILLION if big else 6
    lower = sorted({r.randint(-top, top) for _ in range(n // 2 + 1)})
    upper = sorted({r.randint(-top, top) for _ in range(n // 2 + 1)}, reverse=True)
    points = [[x, r.randint(-top, -1)] for x in lower] + [
        [x, r.randint(1, top)] for x in upper
    ]
    if len(points) < 3:
        points = [[0, 0], [5, 1], [2, 6]]
    q = 1000 if big else 12
    asked = [
        r.choice(points)
        if r.random() < 0.1
        else [r.randint(-top, top), r.randint(-top, top)]
        for _ in range(q)
    ]
    return text([len(points), q], *points, *asked)


@problem(
    "FARTHEST_PAIR",
    "4\n0 0\n3 1\n1 4\n2 2",
    "3\n1 1\n2 2\n5 5",
    edges=[
        "2\n7 7\n7 7",
        "2\n-1000000000 -1000000000\n1000000000 1000000000",
        "4\n0 0\n0 1\n1 0\n1 1",
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 40000, 2)
    if big:
        size = r.choice((1, 30000))
        points = []
        while len(points) < n:
            x, y = ints(r, 2, -BILLION, BILLION)
            if x * x + y * y <= 10**18:
                points.append([x // size, y // size])
    else:
        points = [ints(r, 2, -6, 6) for _ in range(n)]
    return text([n], *points)


@problem(
    "FIRST_CONNECTED",
    "4 3 4\n1 2\n3 4\n2 3\n1 2\n1 4\n2 2\n4 3",
    "3 1 1\n1 2\n1 3",
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000, 2)
    m, q = pick(r, big, 9, 50000), pick(r, big, 9, 50000)
    rows = [pair(r, n) for _ in range(m)]
    return text([n, m, q], *rows, *(ints(r, 2, 1, n) for _ in range(q)))


@problem(
    "KTH_IN_RANGE",
    "6 3\n3 1 4 1 5 9\n1 6 3\n2 4 1\n5 6 2",
    edges=["1 1\n-5\n1 1 1\n"],
    big=1,
)
def _(r, big):
    n, q = (20000, 20000) if big else (r.randint(1, 9), r.randint(1, 6))
    top = BILLION if big else 6
    rows = []
    for _ in range(q):
        a, b = span(r, n)
        rows.append([a, b, r.randint(1, b - a + 1)])
    return text([n, q], ints(r, n, -top, top), *rows)


@problem(
    "METEOR_SHOWERS",
    "3 5 3\n1 3 2 1 3\n10 5 7\n4 2 4\n1 3 1\n3 5 2",
    edges=[
        "1 1 5\n1\n1000000000\n" + "1 1 1000000000\n" * 5,
        "1 1 1\n1\n1000000000\n1 1 1000000000",
        "2 1 1\n1\n1 1\n1 1 1",
    ],
    big=2,
)
def _(r, big):
    n, m, k = (
        (25000, 40000, 25000)
        if big
        else (r.randint(1, 4), r.randint(1, 8), r.randint(1, 7))
    )
    top = 10**5 if big else 5
    return text(
        [n, m, k],
        ints(r, m, 1, n),
        [r.randint(1, 10**9 if big else 40) for _ in range(n)],
        *[[*ints(r, 2, 1, m), r.randint(1, top)] for _ in range(k)],
    )


@problem(
    "KTH_WITH_CHANGES",
    "5 4\n3 1 4 1 5\n2 1 5 3\n1 2 9\n2 1 5 3\n2 2 3 1",
    edges=["1 1\n1000000000\n2 1 1 1", "1 1\n0\n2 1 1 1"],
    big=2,
)
def _(r, big):
    n, q = (30000, 30000) if big else (r.randint(1, 9), r.randint(1, 9))
    top = BILLION if big else 9
    rows = []
    for i in range(q):
        if i < q - 1 and r.random() < 0.5:
            rows.append([1, r.randint(1, n), r.randint(0, top)])
        else:
            a, b = span(r, n)
            rows.append([2, a, b, r.randint(1, b - a + 1)])
    return text([n, q], ints(r, n, 0, top), *rows)


@problem(
    "TWO_EXPLORERS",
    "5 5\n2 3\n4 5\n1 2\n1 3\n3 4\n4\n2 4 3\n2 4 5\n1 2 3\n1 4 4",
    edges=["3 2\n1 2\n2 3\n1\n1 3 3"],
    big=1,
)
def _(r, big):
    n, q = (30000, 25000) if big else (r.randint(3, 8), 5)
    rows = tree_edges(r, n, "random" if big else None)
    rows += [pair(r, n) for _ in range(5000 if big else r.randint(0, 3))]
    r.shuffle(rows)
    return text(
        [n, len(rows)],
        *rows,
        [q],
        *[
            [*pair(r, n), r.randint(3, r.choice((n, max(3, n // 100))))]
            for _ in range(q)
        ],
    )
