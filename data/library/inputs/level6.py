"""Test inputs of the problems of level 6."""

from .common import (
    BILLION,
    PRIMES,
    grid,
    ints,
    pair,
    pick,
    problem,
    text,
    tree,
    tree_edges,
    weighted,
    word,
)


@problem(
    "CLOSE_ROADS",
    "4 5\n1 2\n1 3\n2 4\n3 4\n2 3",
    "3 1\n1 2",
    edges=["2 2\n1 2\n2 1\n"],
    big=3,
)
def _(r, big):
    n, m = (500, 2000) if big else (r.randint(2, 7), r.randint(1, 12))
    rows = [pair(r, n) for _ in range(m)]
    if big:
        for i in range(0, 300, 2):
            rows[i], rows[i + 1] = [1, r.randint(2, n - 1)], [r.randint(2, n - 1), n]
    return text([n, m], *rows)


@problem(
    "MAX_FLOW",
    "4 5\n1 2 3\n1 3 2\n2 3 5\n2 4 2\n3 4 3",
    "3 1\n1 2 5",
    edges=[
        "2 0\n",
        "2 2\n1 2 1000000000\n1 2 1000000000\n",
        "4 5\n1 2 1000000000\n1 3 1000000000\n2 3 1\n2 4 1000000000\n3 4 1000000000\n",
    ],
    big=3,
)
def _(r, big):
    n, m = pick(r, big, 7, 200, 2), pick(r, big, 14, 2000, 0)
    rows = weighted(r, n, m, BILLION if big else 9)
    if big and r.random() < 0.7:  # layers, so that the water has to go a long way
        rows = [[a, min(n, a + r.randint(1, 25)), c] for a, _, c in rows if a < n]
    return text([n, len(rows)], *rows)


@problem(
    "CHOOSE_PROJECTS",
    "3 3\n10 6 5\n4 5 9\n2 1 2\n1 2\n1 3",
    "1 1\n3\n8\n1 1",
    edges=["1 1\n5\n5\n0\n"],
    big=3,
)
def _(r, big):
    n, m = (100, 100) if big else ints(r, 2, 1, 7)
    top = BILLION if big else 15
    rows = []
    for _ in range(n):
        k = r.randint(0, min(m, 9 if big else 3))
        rows.append([k, *r.sample(range(1, m + 1), k)])
    return text([n, m], ints(r, n, 1, top), ints(r, m, 1, top), *rows)


@problem(
    "ESCAPE_ROUTES",
    "3 3 2\n2 2\n1 2",
    "3 3 5\n2 2\n1 2\n2 1\n3 2\n2 3",
    edges=[
        "1 1 1\n1 1",
        text([50, 50, 2500], *[[y, x] for y in range(1, 51) for x in range(1, 51)]),
    ],
    big=3,
)
def _(r, big):
    n, m = (50, 50) if big else (r.randint(3, 5), r.randint(3, 5))
    k = r.choice((190, 175, 150)) if big else r.randint(1, 9)
    if big or r.random() < 0.4:
        side = 26 if big else 3
        top = r.randint(2, max(2, n - side))
        cells = [
            (y, x)
            for y in range(top, min(n, top + side))
            for x in range(top, min(m, top + side))
        ]
    else:
        cells = [(y, x) for y in range(1, n + 1) for x in range(1, m + 1)]
    chosen = r.sample(cells, min(k, len(cells)))
    return text([n, m, len(chosen)], *chosen)


@problem(
    "CHEAPEST_TRANSPORT",
    "4 5 3\n1 2 2 1\n1 3 2 4\n2 3 1 1\n2 4 1 5\n3 4 3 1",
    "2 1 3\n1 2 2 7",
    edges=[
        text([200, 199, 100], *[[i, i + 1, 100, 10**6] for i in range(1, 200)]),
        "2 1 100\n1 2 100 1000000",
        "3 1 1\n1 2 1 1",
    ],
    big=3,
)
def _(r, big):
    n, m, k = (
        (200, 1000, 100) if big else (r.randint(2, 5), r.randint(1, 6), r.randint(1, 3))
    )
    rows = []
    for i in range(m):
        a, b = pair(r, n)
        if big:
            a = r.randint(1, n - 1) if i % 5 else r.randint(1, 5)
            b = r.randint(a + 1, min(n, a + 25)) if i % 5 != 1 else r.randint(n - 9, n)
            if a == b:
                a -= 1
        rows.append(
            [a, b, r.randint(1, 20 if big else 2), r.randint(0, 10**6 if big else 6)]
        )
    return text([n, m, k], *rows)


@problem(
    "STILL_CHAMPION",
    "4\n5 3 4 1\n0 1 0 1\n1 0 2 0\n0 2 0 1\n1 0 1 0",
    "2\n3 1\n0 1\n1 0",
    edges=["2\n0 0\n0 0\n0 0"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 5, 20, 2)
    plays = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            plays[i][j] = plays[j][i] = (
                r.randint(0, 9) if big else r.choice((0, 1, 1, 2))
            )
    low = r.choice((900, 960)) if big else 0
    return text([n], ints(r, n, low, 1000 if big else 5), *plays)


@problem(
    "CENTROID_PATHS", "5 2\n1 2\n2 3\n3 4\n2 5", "1 1", edges=["2 2\n1 2\n"], big=1
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    k = r.choice((2, 20, 300)) if big else r.randint(1, min(n, 5))
    return text(
        [n, k],
        *tree_edges(r, n, r.choice(("deep", "random", "chain")) if big else None),
    )


@problem(
    "NEAREST_RED",
    "5 4\n1 2\n2 3\n2 4\n4 5\n2 5\n1 4\n2 5\n2 3",
    edges=["1 1\n2 1\n"],
    big=2,
)
def _(r, big):
    n, q = (20000, 20000) if big else (r.randint(1, 9), r.randint(1, 9))
    rows = [
        [1 if r.random() < (0.05 if big else 0.4) else 2, r.randint(1, n)]
        for _ in range(q)
    ]
    rows[-1][0] = 2
    return text([n, q], *tree_edges(r, n), *rows)


@problem(
    "PATHS_UP_TO",
    "5 6\n1 2 3\n2 3 4\n2 4 2\n4 5 5",
    "3 0\n1 2 1\n2 3 1",
    edges=[
        "1 5",
        text([30000, 10**9], *[[i, i + 1, 10000] for i in range(1, 30000)]),
        text([30000, 5], *[[1, i, i % 5 + 1] for i in range(2, 30001)]),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 45000)
    shape = r.choice(("random", "deep")) if big else None
    top = r.choice((3, 10000)) if big else 6
    return text(
        [n, r.randint(0, top * r.choice((10, 2000)) if big else 15)],
        *[[a, b, r.randint(1, top)] for a, b in tree_edges(r, n, shape)],
    )


@problem(
    "RACE_LENGTH",
    "5 5\n1 2 2\n2 3 3\n2 4 1\n4 5 2",
    "3 10\n1 2 4\n2 3 5",
    edges=[
        "1 1",
        "2 1000000\n1 2 1000000",
        text([30000, 29999], *[[i, i + 1, 1] for i in range(1, 30000)]),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    top = r.choice((3, 60)) if big else 4
    shape = r.choice(("random", "deep")) if big else None
    return text(
        [n, r.randint(1, top * r.choice((6, 25)) if big else 12)],
        *[[a, b, r.randint(0, top)] for a, b in tree_edges(r, n, shape)],
    )


@problem(
    "BALANCED_ROUTES",
    "4\nBWBW\n1 2\n2 3\n3 4",
    "3\nBBB\n1 2\n1 3",
    edges=[
        text([100000], "BW" * 50000, *[[i, i + 1] for i in range(1, 100000)]),
        "1\nB",
        "2\nBW\n2 1",
        text([30000], "BW" * 15000, *[[i, i + 1] for i in range(1, 30000)]),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    return text(
        [n],
        word(r, n, "BW"),
        *tree_edges(r, n, r.choice(("random", "deep")) if big else None),
    )


@problem(
    "SPLIT_ARRAY",
    "5 2\n1 2 3 4 5",
    "3 3\n4 4 4",
    edges=["1 1\n100000\n", text([3000, 1], [100000] * 3000)],
    big=3,
)
def _(r, big):
    n = pick(r, big, 10, 3000)
    k = r.choice((2, 57, 200)) if big else r.randint(1, n)
    return text([n, k], ints(r, n, 1, 10**5 if big else 9))


@problem(
    "MERGE_PILES",
    "4\n4 1 1 4",
    "1\n5",
    edges=["2\n1000000000 1000000000\n", "5\n1 1 1 1 1\n"],
)
def _(r, big):
    n = pick(r, big, 7, 2000)
    return text([n], ints(r, n, 1, BILLION if big else 12))


@problem(
    "BEST_SEARCH_TREE",
    "3\n10 3 8",
    "4\n1 1 1 1",
    edges=["1\n0", text([2000], [10**6] * 2000), "3\n0 0 0"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 12, 2000)
    return text(
        [n], [x * (r.random() < 0.7) for x in ints(r, n, 0, 10**6 if big else 9)]
    )


@problem(
    "FEW_EQUAL_PAIRS",
    "7 3\n1 1 3 3 3 2 1",
    "4 1\n2 2 2 2",
    edges=["1 1\n1", "3 3\n1 1 1", text([20000, 1], [1] * 20000)],
    big=2,
)
def _(r, big):
    n = pick(r, big, 12, 20000)
    return text(
        [n, r.randint(2, 20) if big else r.randint(1, min(n, 5))],
        [min(n, x) for x in ints(r, n, 1, r.choice((5, 300)) if big else 3)],
    )


@problem(
    "PLANT_TREES",
    "6 3\n4 9 5 -2 7 1",
    "5 3\n-1 5 -1 5 -1",
    edges=[
        "1 1\n-1000000000",
        text([50001, 25001], [BILLION if i % 2 else -BILLION for i in range(50001)]),
        "3 1\n2 2 2",
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 13, 45000)
    top = BILLION if big else 9
    return text([n, r.randint(1, (n + 1) // 2)], ints(r, n, -top, top))


@problem(
    "LINE_MINIMUM",
    "5\n1 1 0\n2 5\n1 -1 4\n2 5\n2 0",
    "2\n1 0 7\n2 -3",
    edges=["4\n1 1000000 1000000000000\n2 1000000\n2 -1000000\n2 0\n"],
    big=1,
)
def _(r, big):
    q, m, c = (50000, 10**6, 10**12) if big else (r.randint(2, 12), 9, 30)
    rows = [[1, r.randint(-m, m), r.randint(-c, c)]]
    curved = r.random() < 0.6
    for _ in range(q - 2):
        if r.random() < 0.5:
            slope = r.randint(
                -m, m
            )  # tangents of a curve: every line is the lowest somewhere
            rows.append(
                [
                    1,
                    slope,
                    -(slope**2) // (4 if big else 3) if curved else r.randint(-c, c),
                ]
            )
        else:
            rows.append([2, r.randint(-m, m)])
    return text([q], *rows, [2, r.randint(-m, m)])


@problem(
    "SQUARED_GROUPS",
    "5 10\n1 2 3 1 4",
    "3 0\n5 5 5",
    edges=[
        "1 0\n0\n",
        "3 1000000000000\n0 0 0\n",
        text([1000, 0], [10000] * 1000),
        text([50000, 10**12], [10000] * 50000),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 60000)
    return text(
        [n, r.randint(0, 10**12 if big else 60)], ints(r, n, 0, 10**4 if big else 9)
    )


@problem(
    "LAST_TREE",
    "5\n1 2 3 4 5\n5 4 3 2 0",
    "3\n1 5 9\n8 7 0",
    edges=["1\n1\n0", "2\n1 1000000000\n1000000000 0"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    top = BILLION if big else 40
    if big and r.random() < 0.7:
        a = [1 + i * i // 2 + i for i in range(n)]
        b = [(n - 1 - i) * (n - 1 - i) // 2 + (n - 1 - i) for i in range(n)]
    else:
        a = [1, *sorted(r.sample(range(2, top), n - 1))]
        b = [*sorted(r.sample(range(1, top), n - 1), reverse=True), 0]
    return text([n], a, b)


@problem(
    "SHORT_LINES",
    "6\n1 0 5 1 0\n2 3\n1 2 4 -1 10\n2 3\n2 5\n2 6",
    edges=[
        "1\n2 0",
        "3\n1 0 100000 1000000 1000000000000\n2 100000\n2 0",
        "2\n1 100000 100000 -1000000 -1000000000000\n2 100000",
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 12, 35000)
    top, steep = (10**5, 10**6) if big else (9, 4)
    rows = []
    for _ in range(n - 1):
        if r.random() < 0.6:
            a, b = sorted(ints(r, 2, 0, top))
            if big and r.random() < 0.5:
                a, b = a // 9, top - (top - b) // 9
            k = r.randint(-steep, steep)
            rows.append([1, a, b, k, -k * r.randint(0, top) + r.randint(-9, 9)])
        else:
            rows.append([2, r.randint(0, top)])
    return text([n], *rows, [2, r.randint(0, top)])


@problem(
    "GROWING_WEIGHTS",
    "5\n5 -1000 1 -3 7",
    "3\n-1 -2 -3",
    edges=["1\n10000000", text([100000], [10**7] * 100000)],
    big=2,
)
def _(r, big):
    n = pick(r, big, 11, 90000)
    top = 10**7 if big else 9
    return text(
        [n],
        [
            r.randint(-top, top)
            + (top // 9 if r.random() < 0.3 else 0)
            - (top // 9 if r.random() < 0.3 else 0)
            if not big
            else r.randint(-top, top)
            for _ in range(n)
        ],
    )


@problem("NIM", "3\n2\n3 3\n3\n1 2 3\n2\n1 4", big=2)
def _(r, big):
    t, rows = pick(r, big, 5, 1000), []
    for _ in range(t):
        n = r.randint(1, 60) if big else r.randint(1, 3)
        a = ints(r, n, 1, 10**6 if big else 5)
        rest = 0
        for x in a:
            rest ^= x
        if rest and r.random() < 0.5:
            a.append(rest)
        rows += [[len(a)], a]
    return text([t], *rows)


@problem(
    "NIM_FIRST_MOVE",
    "3\n3 4 5",
    "2\n4 4",
    edges=["1\n1000000000\n", "3\n1 1 1\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 4, 50000)
    return text([n], ints(r, n, 1, BILLION if big else 6))


@problem(
    "STAIRCASE_NIM",
    "3\n3\n1 5 1\n2\n0 4\n3\n2 1 1",
    edges=["1\n1\n0", text([1], [100], [BILLION] * 100)],
    big=2,
)
def _(r, big):
    rows = []
    for _ in range(1000 if big else 4):
        n = r.randint(20, 100) if big else r.randint(1, 4)
        a = ints(r, n, 0, BILLION if big else 2)
        if r.random() < 0.5:
            nim = 0
            for x in a[::2]:
                nim ^= x
            a[0] ^= nim
        a = [min(BILLION, x) for x in a]
        rows += [[n], a]
    return text([len(rows) // 2], *rows)


@problem(
    "SUBTRACTION_GAME",
    "2 2 5\n3\n3 2 5 12\n3 2 4 7\n4 2 3 7 12",
    edges=["1 10000\n2\n1 9999\n2 10000 10000", "1 1\n1\n1 0"],
    big=2,
)
def _(r, big):
    k = r.randint(5, 50) if big else r.randint(1, 4)
    s = r.sample(range(1, 200 if big else 8), k)
    rows = []
    for _ in range(900 if big else 4):
        n = r.randint(1, 100) if big and r.random() < 0.3 else r.randint(1, 3)
        rows.append([n, *ints(r, n, 0, 10**4 if big else 9)])
    return text([k, *s], [len(rows)], *rows)


@problem("SPLIT_HEAPS", "3\n1\n3\n1\n2\n2\n5 5", edges=["2\n1\n1\n3\n1 2 3\n"])
def _(r, big):
    rows = []
    t = 60 if big else 4
    for _ in range(t):
        n = r.randint(1, 1000) if big else r.randint(1, 3)
        rows += [[n], ints(r, n, 1, 2000 if big else 8)]
    return text([t], *rows)


@problem(
    "CUT_THE_BRANCHES",
    "4\n1 2 1",
    "3\n1 1",
    edges=["1\n\n", "2\n1", text([50000], range(1, 50000))],
    big=3,
)
def _(r, big):
    n = pick(r, big, 9, 80000)
    return text(
        [n], tree(r, n, r.choice(("random", "deep", "wide")) if big else None)[2:]
    )


@problem(
    "TWO_COINS",
    "3\n3 5 11\n4 6 7\n5 7 3",
    edges=[
        "4\n1 1 0\n1000000000 999999999 1000000000000000000\n1 1000000000 999999999\n999999999 1000000000 999999998000000000\n"
    ],
    big=1,
)
def _(r, big):
    t = pick(r, big, 6, 15000)
    top, most = (BILLION, 10**18) if big else (12, 60)
    return text([t], *[[*ints(r, 2, 1, top), r.randint(0, most)] for _ in range(t)])


@problem(
    "LINEAR_CONGRUENCE",
    "4\n3 1 7\n4 6 10\n2 5 8\n5 0 9",
    edges=[
        "4\n0 0 1\n0 3 1000000000000000000\n999999999999999999 1 1000000000000000000\n0 0 5"
    ],
    big=2,
)
def _(r, big):
    t = 9000 if big else 8
    rows = []
    for _ in range(t):
        g = r.choice((1, 1, 2, 30, 10**6)) if big else r.randint(1, 4)
        m = r.randint(1, 10**18 // g if big else 12)
        rows.append(
            [
                r.randrange(m) * g,
                r.randrange(m) * g + (r.random() < 0.1 and g > 1),
                m * g,
            ]
        )
    return text([t], *rows)


@problem(
    "LUCAS_BINOMIAL",
    "5 4\n6 2\n10 5\n12 1\n3 3",
    edges=[
        "2 2\n1000000000000000000 0\n1000000000000000000 524288",
        "99991 2\n1000000000000000000 3\n99991 7",
    ],
    big=2,
)
def _(r, big):
    p = r.choice((2, 97, 997)) if big else r.choice((2, 3, 5, 7))
    rows = []
    for _ in range(8000 if big else 8):
        if big:
            digits = [r.randrange(p) for _ in range(40)]
            lower = [r.randint(0, d) for d in digits]
            n = k = 0
            for d, e in zip(digits, lower, strict=True):
                if n * p + d <= 10**18:
                    n, k = n * p + d, k * p + e
        else:
            n = r.randint(0, 60)
            k = r.randint(0, n)
        rows.append([n, k])
    return text([p, len(rows)], *rows)


@problem(
    "CHINESE_REMAINDER",
    "3\n3 2\n5 3\n7 2",
    "2\n4 1\n6 2",
    edges=[
        "1\n1 0\n",
        "2\n1000000000 999999999\n999999999 999999998\n",
        "2\n4 3\n6 5\n",
    ],
    big=5,
)
def _(r, big):
    n = pick(r, big, 4, 10)
    common, parts = 1, []
    from math import lcm

    while len(parts) < n:
        m = r.randint(1, r.choice((60, 10**5, BILLION)) if big else 12)
        if lcm(common, m) <= 10**18:
            common = lcm(common, m)
            parts.append(m)
        elif big:
            parts.append(r.choice([p for p in parts if p > 1] or [1]))
    x = r.randrange(common)
    wrong = r.random() < 0.3
    return text(
        [n],
        *(
            [m, r.randrange(m) if wrong and i == n - 1 else x % m]
            for i, m in enumerate(parts)
        ),
    )


@problem(
    "DISCRETE_LOG",
    "3\n3 13 17\n2 1 7\n2 3 7",
    edges=[
        "2\n1 1 2\n1 2 3\n",
        "3\n5 1000000006 1000000007\n5 123456789 1000000007\n4 5 1000000007\n",
    ],
)
def _(r, big):
    t = 50 if big else 5
    primes = (
        [1000000007, 998244353, 999999937] if big else [2, 3, 5, 7, 11, 13, 31, 97, 101]
    )
    rows = []
    for _ in range(t):
        p = r.choice(primes)
        rows.append([r.randint(1, p - 1), r.randint(1, p - 1), p])
    return text([t], *rows)


@problem(
    "MODULAR_ROOT",
    "4\n2 7\n3 7\n0 5\n1 2",
    edges=["4\n5 998244353\n1000000005 1000000007\n1 998244353\n998244352 998244353"],
    big=2,
)
def _(r, big):
    primes = [
        998244353,
        1000000007,
        1000000009 - 2,
        469762049,
        167772161,
        754974721,
        104857601,
        999999937,
        10007,
    ]
    return text(
        [1000 if big else 8],
        *[
            [r.randrange(p), p]
            for p in (
                r.choice(primes if big else PRIMES[:12])
                for _ in range(1000 if big else 8)
            )
        ],
    )


@problem(
    "SHUFFLE_POWER",
    "5 2\n2 1 4 5 3",
    "3 0\n3 1 2",
    edges=["1 1000000000000000000\n1\n", "2 999999999999999999\n2 1\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 40000)
    return text([n, r.randint(0, 10**18 if big else 20)], r.sample(range(1, n + 1), n))


@problem(
    "SHUFFLE_ORDER", "5\n2 1 4 5 3", "3\n1 2 3", edges=["1\n1\n", "4\n2 3 4 1\n"], big=1
)
def _(r, big):
    n = pick(r, big, 10, 60000)
    order, p, i, size = r.sample(range(1, n + 1), n), [0] * n, 0, 1
    while i < n:
        size = min(n - i, size + r.randint(0, 3) if big else r.randint(1, 4))
        cycle = order[i : i + size]
        for a, b in zip(cycle, cycle[1:] + cycle[:1], strict=True):
            p[a - 1] = b
        i += size
    return text([n], p)


@problem(
    "TURNED_TILES",
    "2 2",
    "1 5",
    "3 2",
    edges=["1000000000 1000000000", "999999999 999999999", "1 1", "2 5"],
    big=3,
)
def _(r, big):
    return text(
        ints(r, 2, 10**6, BILLION) if big else [r.randint(1, 40), r.randint(1, 30)]
    )


@problem(
    "BRACELETS",
    "4\n3 2\n4 2\n6 2\n5 3",
    edges=["4\n1 7\n2 3\n1000000 1000000000\n999983 2"],
    big=2,
)
def _(r, big):
    t = 100 if big else 5
    return text(
        [t],
        *[
            [r.randint(1, 10**6), r.randint(1, BILLION)]
            if big
            else [r.randint(1, 9), r.randint(1, 4)]
            for _ in range(t)
        ],
    )


@problem(
    "FIFTEEN_PUZZLE",
    "3\n3\n1 2 3\n4 5 6\n7 0 8\n3\n1 2 3\n4 5 6\n8 7 0\n2\n0 1\n3 2",
    edges=["1\n4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n13 15 14 0"],
    big=2,
)
def _(r, big):
    rows = []
    for _ in range(100 if big else 6):
        n = r.randint(20, 30) if big else r.randint(2, 4)
        a = r.sample(range(n * n), n * n)
        rows += [[n], *[a[i * n : i * n + n] for i in range(n)]]
    return text([100 if big else 6], *rows)


@problem(
    "NECKLACES",
    "3 2",
    "4 3",
    edges=[
        "1 1\n",
        "1 1000000000\n",
        "1000000 1000000000\n",
        "720720 2\n",
        "999983 7\n",
    ],
    big=2,
)
def _(r, big):
    return text(
        [r.randint(1, 10**6 if big else 40), r.randint(1, BILLION if big else 9)]
    )


@problem(
    "DETERMINANT",
    "2\n1 2\n3 4",
    "3\n2 0 0\n0 3 0\n0 0 5",
    edges=["1\n-1\n", "2\n0 1\n1 0\n", "2\n1 2\n2 4\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 5, 130)
    top = BILLION if big else 3
    return text([n], *[ints(r, n, -top, top) for _ in range(n)])


@problem(
    "XOR_BASIS",
    "3 4\n1 2 3\n0 3 4 1",
    "1 1\n0\n5",
    edges=[text([60, 3], [2**i for i in range(59)] + [0], [0, 10**18 // 2, 2**58])],
    big=1,
)
def _(r, big):
    n, q = (
        pick(r, big, 6, 50000 if big and r.random() < 0.3 else 45),
        pick(r, big, 8, 25000),
    )
    top = 10**18 if big else 31
    source = [x & r.getrandbits(60) for x in ints(r, 40 if big else 4, 0, top)]
    a = r.choices(source, k=n)
    asked = []
    for _ in range(q):
        x = 0
        for y in r.sample(a, min(3, n)):
            x ^= y
        asked.append(x if r.random() < 0.5 and x <= top else r.randint(0, top))
    return text([n, q], a, asked)


@problem(
    "LINEAR_SYSTEM",
    "2\n1 1 5\n1 998244352 1",
    "2\n1 2 3\n2 4 6",
    "2\n1 2 3\n2 4 7",
    edges=["1\n0 0\n", "1\n0 5\n", "1\n2 1\n", "2\n0 1 4\n1 0 7\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 4, 130)
    top = 998244352 if big else 2
    rows = [ints(r, n + 1, 0, top) for _ in range(n)]
    return text([n], *rows)


@problem(
    "LIGHTS_OUT",
    "2 2\n10\n01",
    "3 3\n010\n111\n010",
    "1 2\n10",
    edges=[
        "1 1\n1",
        "1 1\n0",
        "4 4\n0000\n0000\n0000\n0000",
        text([19, 19], *["0" * 19] * 19),
    ],
    big=3,
)
def _(r, big):
    n, m = (r.randint(17, 20), r.randint(17, 20)) if big else ints(r, 2, 1, 5)
    presses = grid(r, n, m, "01", [1, 1])
    if r.random() < 0.6:
        rows = []
        for y in range(n):
            row = ""
            for x in range(m):
                around = [(y, x), (y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
                row += str(
                    sum(
                        presses[v][u] == "1"
                        for v, u in around
                        if 0 <= v < n and 0 <= u < m
                    )
                    % 2
                )
            rows.append(row)
        presses = rows
    return text([n, m], *presses)


@problem(
    "COUNT_SPANNING_TREES",
    "4 5\n1 2\n2 3\n3 4\n4 1\n1 3",
    "3 3\n1 2\n1 2\n2 3",
    "3 1\n1 2",
    edges=["1 0", "2 0"],
    big=2,
)
def _(r, big):
    n, m = (200, r.choice((900, 10000))) if big else (r.randint(1, 6), r.randint(0, 11))
    rows = [pair(r, n) for _ in range(m)] if n > 1 else []
    return text([n, len(rows)], *rows)


@problem(
    "KTH_XOR",
    "3 4\n1 2 3\n1 2 4 5",
    "2 3\n4 6\n2 3 4",
    edges=[
        "1 2\n0\n1 2",
        "2 3\n1000000000000000000 999999999999999999\n1 4 1000000000000000000",
    ],
    big=2,
)
def _(r, big):
    if big:
        n, q = r.choice((58, 9000)), 20000
        size = r.choice((40, 59))
        a = [min(10**18, x) for x in ints(r, n, 0, 2**size)]
        ks = ints(r, q, 1, min(10**18, 2**size))
    else:
        n, q = r.randint(1, 5), 6
        a, ks = ints(r, n, 0, 31), ints(r, q, 1, 20)
    return text([n, q], a, ks)


@problem(
    "HUGE_PRODUCT",
    "12\n-34",
    "0\n-5",
    edges=[
        "9\n9",
        "-1\n-1",
        "9" * 100000 + "\n" + "9" * 100000,
        "1" + "0" * 99999 + "\n7",
    ],
    big=2,
)
def _(r, big):
    sizes = [r.randint(80000, 100000) if big else r.randint(1, 25) for _ in range(2)]
    rows = [
        r.choice(("", "-")) + r.choice("123456789") + word(r, n - 1, "0123456789")
        for n in sizes
    ]
    return text(*rows)


@problem(
    "POLYNOMIAL_PRODUCT",
    "1 2\n1 2\n3 0 1",
    "0 0\n998244352\n998244352",
    edges=["0 3\n0\n1 2 3 4\n"],
    big=1,
)
def _(r, big):
    n, m = (50000, 49999) if big else ints(r, 2, 0, 8)
    top = 998244352 if big and r.random() < 1 else 50
    return text([n, m], ints(r, n + 1, 0, top), ints(r, m + 1, 0, top))


@problem(
    "SUM_COUNTS", "3 2 3\n1 2 2\n0 3", "1 1 1\n1\n1", edges=["2 2 1\n0 0\n0 0\n"], big=1
)
def _(r, big):
    n, k, m = (30000, 30000, 20000) if big else (*ints(r, 2, 1, 7), r.randint(1, 6))
    return text([n, k, m], ints(r, n, 0, m), ints(r, k, 0, m))


@problem(
    "BEST_SHIFT",
    "abbab\nbba",
    "aaa\nb",
    edges=["a\na\n", "b\na\n", "a" * 100000 + "\n" + "a" * 50000 + "\n"],
)
def _(r, big):
    n = pick(r, big, 14, 10**5)
    return (
        word(r, n, "ab")
        + "\n"
        + word(r, 40000 if big else r.randint(1, n), "ab")
        + "\n"
    )


@problem(
    "WILDCARD_SEARCH",
    "abcab?a\na?a",
    "aabab\nab",
    "abc\nd",
    edges=["?\n?", "a\nb", "a" * 100000 + "\n" + "a" * 50000],
    big=2,
)
def _(r, big):
    n = pick(r, big, 14, 100000)
    if big:
        m = r.choice((8, 20000))
        base = word(r, 50, "abc") * (n // 50)
        text_ = "".join(c if r.random() < 0.9995 else r.choice("?abc") for c in base)
        start = r.randint(0, n - m)
        pattern = "".join(
            c if r.random() < 0.7 else "?" for c in text_[start : start + m]
        )
    else:
        text_ = word(r, n, "ab?")
        pattern = word(r, r.randint(1, min(n, 4)), "ab?")
    return text(text_, pattern)


@problem(
    "PRODUCTS_OF_K",
    "4 2\n1 2 3 4",
    "3 3\n5 6 7",
    edges=[
        "1 1\n0",
        "1 1\n1000000000",
        text([50000, 1], [BILLION] * 50000),
        text([50000, 25000], [1] * 50000),
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 30, 50000)
    return text([n, r.randint(1, n)], ints(r, n, 0, BILLION))
