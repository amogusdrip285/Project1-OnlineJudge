"""Test inputs of the problems of level 4."""

from .common import (
    BILLION,
    LOWER,
    PRIMES,
    acyclic,
    boss_edges,
    directed,
    grid,
    ints,
    maze,
    pair,
    pick,
    problem,
    put,
    span,
    text,
    tree,
    tree_edges,
    weighted,
    word,
)


@problem(
    "MEETING_TOWN",
    "5 5\n1 3 5\n1 2 4\n2 3 3\n2 4 1\n4 5 2\n3 5 9",
    "3 1\n1 2 3\n1 2 5",
    edges=["1 0\n1 1 1", "3 2\n1 1 3\n1 2 1000000000\n2 3 1000000000"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 7, 30000), pick(r, big, 10, 50000, 0)
    rows = weighted(r, n, m, BILLION if big else 9)
    return text([n, len(rows)], ints(r, 3, 1, n), *rows)


@problem(
    "SHORTEST_PATH",
    "4 5\n1 2 1\n2 3 1\n3 4 1\n1 4 9\n1 3 5",
    "3 1\n1 2 4",
    edges=[
        "2 0\n",
        "2 1\n2 1 5\n",
        text([50000, 49999], *([i, i + 1, BILLION] for i in range(1, 50000))),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 7, 50000, 2), pick(r, big, 12, 50000, 0)
    rows = directed(r, n, m, BILLION) if big else weighted(r, n, m, 9)
    r.shuffle(rows)
    return text([n, len(rows)], *rows)


@problem(
    "ALL_PAIRS", "4 4 3\n1 2 5\n2 3 2\n1 3 9\n3 1 8\n1 3\n3 1\n1 4", "1 0 1\n1 1", big=3
)
def _(r, big):
    n, m, q = pick(r, big, 7, 120), pick(r, big, 9, 10**4, 0), pick(r, big, 9, 10**4)
    rows = weighted(r, n, r.choice((150, m)) if big else m, BILLION if big else 9)
    return text([n, len(rows), q], *rows, *(ints(r, 2, 1, n) for _ in range(q)))


@problem(
    "COUNT_SHORTEST",
    "4 5\n1 2 1\n1 3 2\n2 4 3\n3 4 2\n2 3 1",
    "2 1\n2 1 5",
    edges=["2 3\n1 2 1\n1 2 1\n1 2 2\n"],
    big=2,
)
def _(r, big):
    if big:
        n, rows = 20000, []
        for i in range(1, n):
            rows += [[i, i + 1, 1], [i, min(n, i + r.randint(1, 3)), r.randint(1, 3)]]
        r.shuffle(rows)
    else:
        n = r.randint(2, 6)
        rows = [[*pair(r, n), r.randint(1, 4)] for _ in range(r.randint(1, 10))]
    return text([n, len(rows)], *rows)


@problem(
    "NEGATIVE_CYCLE",
    "3 3\n1 2 4\n2 3 -6\n3 1 1",
    "2 2\n1 2 5\n2 1 -5",
    edges=["1 1\n1 1 -1\n", "1 1\n1 1 0\n"],
    big=3,
)
def _(r, big):
    n, m = (1000, 5000) if big else (r.randint(1, 6), r.randint(1, 10))
    height = ints(r, n + 1, 0, 10**8 if big else 5)
    rows = []
    for i in range(m):
        a, b = ints(r, 2, 1, n)
        if big and i < n:
            a, b = i + 1, i % n + 1
        rows.append([a, b, height[b] - height[a] + r.randint(0, 3)])
    if r.random() < 0.6:
        rows[r.randrange(m)][2] -= r.randint(1, 5)
    return text([n, m], *rows)


@problem(
    "FLIGHT_COUPON",
    "3 4\n1 2 3\n2 3 1\n1 3 7\n2 1 5",
    "2 1\n2 1 4",
    edges=["2 1\n1 2 1\n"],
    big=2,
)
def _(r, big):
    n, m = (15000, 30000) if big else (r.randint(2, 6), r.randint(1, 10))
    rows = [[*pair(r, n), r.randint(1, BILLION if big else 20)] for _ in range(m)]
    if big:
        for i in range(1, n):
            rows[i][:2] = [i, i + 1] if i % 3 else [max(1, i - 5), i + 1]
    return text([n, m], *rows)


@problem(
    "PRINT_ROUTE",
    "5 6\n1 2 2\n2 5 5\n1 3 3\n3 5 4\n1 4 1\n4 3 2",
    "3 1\n1 2 4",
    edges=[
        "2 0",
        "2 2\n1 2 5\n2 1 4",
        text([1000, 999], *[[i, i + 1, 1000000] for i in range(1, 1000)]),
    ],
    big=2,
)
def _(r, big):
    n, m = pick(r, big, 7, 1000, 2), pick(r, big, 12, 9000, 0)
    return text([n, m], *weighted(r, n, m, r.choice((3, 10**6)) if big else 3))


@problem(
    "FLIGHT_BUDGET",
    "4 5 5\n1 2 1 4\n2 4 1 3\n1 3 5 1\n3 4 5 1\n1 4 20 0",
    "2 1 3\n1 2 7 4",
    edges=["2 0 0", "2 1 0\n1 2 1000000 0"],
    big=2,
)
def _(r, big):
    n, m, k = (
        (200, 2000, 500)
        if big
        else (r.randint(2, 6), r.randint(0, 10), r.randint(0, 10))
    )
    rows = []
    for _ in range(m):
        a, b = pair(r, n)
        if big and b > a:
            b = min(n, a + 1 + (b - a) // 8)
        t = r.randint(1, 10**6 if big else 9)
        rows.append([a, b, t, (10**6 - t) // 15000 if big else r.randint(0, 5)])
    return text([n, m, k], *rows)


@problem(
    "EASIEST_HIKE",
    "3 3\n1 2 2\n3 8 2\n5 3 5",
    "1 3\n4 4 9",
    edges=["1 1\n7", "2 1\n0\n1000000000"],
    big=2,
)
def _(r, big):
    n, m = (170, 180) if big else ints(r, 2, 1, 5)
    top = BILLION if big else 20
    return text([n, m], *[ints(r, m, 0, top) for _ in range(n)])


@problem(
    "BREAK_WALLS",
    "3 3\n.#.\n##.\n...",
    "1 4\n....",
    edges=["1 1\n.\n", "1 5\n.###.\n"],
    big=3,
)
def _(r, big):
    n, m = (400, 400) if big else ints(r, 2, 1, 6)
    walls = r.choice((45, 60, 80)) if big else 55
    rows = grid(r, n, m, "#.", [walls, 100 - walls])
    rows[0] = put(rows[0], 0, ".")
    rows[-1] = put(rows[-1], m - 1, ".")
    return text([n, m], *rows)


@problem(
    "TURN_ROADS",
    "4 4\n2 1\n2 3\n4 3\n4 1",
    "3 1\n1 2",
    edges=["2 1\n2 1\n", "2 2\n2 1\n1 2\n"],
    big=2,
)
def _(r, big):
    n, m = (20000, 30000) if big else (r.randint(2, 8), r.randint(1, 10))
    rows = [pair(r, n) for _ in range(m)]
    if big:
        for i in range(m):
            a = r.randint(1, n - 1)
            b = min(n, a + r.randint(1, 4))
            rows[i] = [b, a] if r.random() < 0.6 else [a, b]
    return text([n, m], *rows)


@problem(
    "ARROW_GRID", "3 3\nRRD\nULL\nRRR", "1 1\nL", edges=["1 4\nLLLL\n", "2 2\nDD\nRR\n"]
)
def _(r, big):
    n, m = (600, 700) if big else ints(r, 2, 1, 5)
    return text([n, m], *grid(r, n, m, "UDLR", [1, 1, 1, 1]))


@problem(
    "ROBOT_TURNS",
    "3 4\nS..#\n.#..\n...E",
    "1 3\nS#E",
    edges=["1 2\nSE", "2 1\nE\nS"],
    big=2,
)
def _(r, big):
    return (
        maze(r, 300, 300, r.choice((10, 25)))
        if big
        else maze(r, r.randint(1, 6), r.randint(2, 6), 30)
    )


@problem(
    "FREE_BUSES",
    "5 5\n1 2 1\n1 3 0\n3 2 0\n2 4 1\n5 1 0",
    edges=[
        "1 1\n1 1 1",
        text([40000, 39999], *[[i, i + 1, i % 2] for i in range(1, 40000)]),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 20000), pick(r, big, 14, 50000)
    return text([n, m], *[[*ints(r, 2, 1, n), int(r.random() < 0.6)] for _ in range(m)])


@problem(
    "LAND_AND_WATER",
    "3 4\n##..\n#..#\n..##",
    "1 5\n#.#.#",
    edges=["1 1\n#", "2 2\n##\n##"],
    big=2,
)
def _(r, big):
    n, m = (400, 400) if big else ints(r, 2, 1, 7)
    return text([n, m], *grid(r, n, m, "#.", [r.choice((1, 2)), 1]))


@problem(
    "TWO_COLOR_BRIDGES",
    "4 4\n1 2 R\n2 4 B\n1 3 R\n3 4 R",
    "3 1\n1 2 B",
    edges=[
        "2 0",
        text([30000, 29999], *[[i, i + 1, "RB"[i % 2]] for i in range(1, 30000)]),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 7, 30000, 2), pick(r, big, 11, 45000, 0)
    return text([n, m], *[[*pair(r, n), r.choice("RB")] for _ in range(m)])


@problem(
    "FARTHEST_FROM_SEA",
    "4 5\n.####\n#####\n#####\n####.",
    "1 2\n..",
    edges=["1 3\n##.\n", text([1000, 1000], "." + "#" * 999, *["#" * 1000] * 999)],
)
def _(r, big):
    n, m = (900, 800) if big else ints(r, 2, 1, 8)
    rows = grid(r, n, m, "#.", [5000 if big else 9, 1])
    i = r.randrange(n)
    rows[i] = put(rows[i], r.randrange(m), ".")
    return text([n, m], *rows)


@problem(
    "ROTTEN_ORANGES",
    "3 3\nRFF\nFF.\n.FF",
    "2 3\nRF.\n..F",
    edges=[
        "1 1\n.",
        "1 1\nF",
        "1 1\nR",
        text([500, 500], "R" + "F" * 499, *["F" * 500] * 499),
    ],
    big=2,
)
def _(r, big):
    n, m = (400, 400) if big else ints(r, 2, 1, 6)
    return text(
        [n, m],
        *grid(r, n, m, "RF.", [1, 9000, r.choice((0, 2000))] if big else [1, 5, 1]),
    )


@problem(
    "NEAREST_SHOP",
    "5 4 2\n1 5\n1 2\n2 3\n3 4\n4 5",
    "3 1 1\n1\n1 2",
    edges=["1 0 1\n1\n"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 50000), pick(r, big, 9, 50000, 0)
    k = r.choice((1, 5, 1000)) if big else r.randint(1, max(1, n // 3))
    rows = (
        tree_edges(r, n, "deep")
        if big and r.random() < 0.5
        else [pair(r, n) for _ in range(m)]
        if n > 1
        else []
    )
    return text([n, len(rows), k], r.sample(range(1, n + 1), k), *rows)


@problem(
    "FIRE_ESCAPE",
    "4 5\n#####\n#A..#\n#F...\n#####",
    "3 3\n###\n#A#\n###",
    edges=["1 1\nA\n", "3 3\nFFF\nFAF\nFFF\n", "3 4\n####\n#A..\n####\n"],
)
def _(r, big):
    n, m = (700, 600) if big else ints(r, 2, 1, 7)
    rows = grid(r, n, m, ".#F", [90000, 25000, 1] if big else [12, 5, 1])
    i, j = (n // 2, m // 2) if big else (r.randrange(n), r.randrange(m))
    rows[i] = put(rows[i], j, "A")
    return text([n, m], *rows)


@problem(
    "NEAREST_HOSPITALS",
    "5 5 3\n1 4 5\n1 2 3\n2 3 2\n3 4 4\n3 5 6\n1 5 12",
    "3 1 2\n1 3\n1 2 5",
    edges=[
        "2 1 2\n1 2\n1 2 1000000000",
        text(
            [30000, 29999, 2],
            [1, 30000],
            *[[i, i + 1, BILLION] for i in range(1, 30000)],
        ),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 35000, 2), pick(r, big, 11, 45000, 0)
    k = r.choice((5, 300)) if big else r.randint(2, n)
    return text(
        [n, m, k],
        r.sample(range(1, n + 1), k),
        *weighted(r, n, m, BILLION if big else 9),
    )


@problem(
    "SHORTEST_BRIDGE",
    "4 5\n##...\n#....\n...##\n....#",
    "1 3\n#.#",
    edges=[text([500, 500], "#" + "." * 499, *["." * 500] * 498, "." * 499 + "#")],
    big=2,
)
def _(r, big):
    n, m = (450, 450) if big else (r.randint(1, 5), r.randint(3, 7))
    split = r.randint(1, m - 2)
    rows = [["."] * m for _ in range(n)]
    for low, high in ((0, split - 1), (split + 1, m - 1)):
        y, x = r.randrange(n), r.randint(low, high)
        for _ in range(60000 if big else r.randint(1, 12)):
            rows[y][x] = "#"
            dy, dx = r.choice(((0, 1), (1, 0), (0, -1), (-1, 0)))
            if 0 <= y + dy < n and low <= x + dx <= high:
                y, x = y + dy, x + dx
    return text([n, m], *map("".join, rows))


@problem(
    "SAFEST_PATH",
    "4 4\n...T\n....\n....\nT...",
    "1 3\n.T.",
    edges=["1 1\nT", "2 2\n..\nT."],
    big=2,
)
def _(r, big):
    n, m = (400, 400) if big else ints(r, 2, 1, 7)
    rows = grid(r, n, m, "T.", [1, r.choice((2000, 30000)) if big else 8])
    y = r.randrange(n)
    rows[y] = put(rows[y], r.randrange(m), "T")
    return text([n, m], *rows)


@problem(
    "COUNT_ROUTES",
    "4 5\n1 2\n1 3\n2 4\n3 4\n2 3",
    "3 1\n1 2",
    edges=["1 0\n", "2 2\n1 2\n1 2\n", "2 1\n2 1\n"],
    big=2,
)
def _(r, big):
    n, m = (18000, 36000) if big else (r.randint(2, 7), r.randint(0, 11))
    order = [1, *r.sample(range(2, n), n - 2), n]
    rows = []
    for _ in range(m):
        i = r.randint(0, n - 2)
        rows.append([order[i], order[min(n - 1, i + r.randint(1, 3))]])
    if big:
        rows[: n - 1] = [[order[i], order[i + 1]] for i in range(n - 1)]
        r.shuffle(rows)
    return text([n, len(rows)], *rows)


@problem(
    "COURSE_ORDER",
    "4 3\n3 1\n1 2\n4 2",
    "2 2\n1 2\n2 1",
    edges=["1 0\n", text([50000, 0]), "3 1\n3 1\n"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 7, 50000), pick(r, big, 9, 50000, 0)
    rows = acyclic(r, n, m)
    if not big and n > 1 and r.random() < 0.2:
        rows.append(pair(r, n))
    return text([n, len(rows)], *rows)


@problem(
    "LONGEST_DAG_PATH",
    "4 4\n1 2 3\n2 4 4\n1 3 5\n3 4 1",
    "2 0",
    edges=[
        "1 0\n",
        text([50000, 49999], *([i + 1, i, BILLION] for i in range(1, 50000))),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 7, 50000), pick(r, big, 10, 50000, 0)
    rows = [[*e, r.randint(1, BILLION if big else 9)] for e in acyclic(r, n, m)]
    return text([n, len(rows)], *rows)


@problem(
    "PROJECT_TIME",
    "4 3\n3 2 5 1\n1 2\n1 3\n2 4",
    "2 2\n1 1\n1 2\n2 1",
    edges=["1 0\n1000000000\n", "1 1\n5\n1 1\n"],
    big=2,
)
def _(r, big):
    n, m = (20000, 30000) if big else (r.randint(1, 7), r.randint(0, 9))
    order = r.sample(range(1, n + 1), n)
    rows = []
    if n > 1:
        for _ in range(m):
            i = r.randint(0, n - 2)
            rows.append([order[i], order[min(n - 1, i + r.randint(1, 5))]])
        if rows and not big and r.random() < 0.2:
            rows[0].reverse()
    return text([n, len(rows)], ints(r, n, 1, BILLION if big else 9), *rows)


@problem(
    "SMALLEST_ORDER",
    "5 4\n5 1\n3 1\n4 2\n1 2",
    "2 2\n1 2\n2 1",
    edges=["1 0", "1 1\n1 1", "3 2\n3 1\n3 1"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 40000), pick(r, big, 9, 40000, 0)
    rows = acyclic(r, n, m)
    if not big and r.random() < 0.2 and n > 1:
        rows.append(pair(r, n))
    return text([n, len(rows)], *rows)


@problem(
    "ONLY_ONE_ORDER",
    "4 5\n2 4\n1 2\n1 4\n3 1\n3 4",
    "3 2\n1 2\n1 3",
    edges=["2 1\n2 1"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 6, 30000, 2)
    place = r.sample(range(1, n + 1), n)
    rows = [[place[i], place[i + 1]] for i in range(n - 1)]
    if r.random() < 0.25:
        rows.pop()
    for _ in range(15000 if big else r.randint(1, 6)):
        i, j = sorted(r.sample(range(n), 2))
        rows.append([place[i], place[j]])
    r.shuffle(rows)
    return text([n, len(rows)], *rows)


@problem(
    "GROWING_WORDS", "6\nat\na\nchat\ncat\ndog\nhat", "2\nab\ncd", edges=["1\nx"], big=2
)
def _(r, big):
    words, w = set(), ""
    while len(words) < (2000 if big else 9):
        if len(w) >= (20 if big else 6) or r.random() < 0.15:
            w = ""
        i = r.randint(0, len(w))
        w = w[:i] + r.choice("abcdef" if big else "ab") + w[i:]
        words.add(w)
    words = r.sample(sorted(words), len(words) if big else r.randint(1, 9))
    return text([len(words)], *words)


@problem(
    "SAFE_PLACES",
    "6 6\n1 2\n2 3\n3 1\n3 4\n5 4\n6 5",
    "2 2\n1 2\n2 1",
    edges=["1 0", "1 1\n1 1"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 40000), pick(r, big, 9, 40000, 0)
    rows = acyclic(r, n, m)
    if n > 1:
        rows += [pair(r, n) for _ in range(r.randint(0, 2))]
    return text([n, len(rows)], *rows)


@problem(
    "ROTATED_WORD",
    "listen\ntenlis",
    "abc\nacb",
    "same\nsame",
    edges=["a\nb", "a" * 99999 + "b\n" + "b" + "a" * 99999, "abab\nbaba"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 200000)
    a = word(r, n, "ab" if r.random() < 0.7 else LOWER)
    k = r.randrange(n)
    b = a[k:] + a[:k]
    if r.random() < 0.3:
        b = put(b, r.randrange(n), "a")
    return text(a, b)


@problem(
    "FIND_PATTERN",
    "aaa\naa",
    "banana\nx",
    edges=[
        "a\na\n",
        "a\nab\n",
        text("a" * 100000, "a" * 50000),
        text("ab" * 50000, "aba"),
        text("a" * 50000 + "b" + "a" * 49999, "a" * 49999 + "b"),
    ],
    big=1,
)
def _(r, big):
    s = word(r, pick(r, big, 14, 10**5), "ab")
    k = r.randint(1, min(len(s), 12 if big else 4))
    at = r.randint(0, len(s) - k)
    return text(s, s[at : at + k])


@problem(
    "SHORTEST_PERIOD",
    "abcabca",
    "abcd",
    edges=[
        "a\n",
        "a" * 100000 + "\n",
        "a" * 50000 + "b" + "a" * 49999 + "\n",
        "aabaaab\n",
    ],
)
def _(r, big):
    p = word(r, r.randint(1, 30000 if big else 5), "ab")
    n = 10**5 if big else r.randint(1, 14)
    return (p * n)[:n] + "\n"


@problem("BORDERS_OF_WORD", "abacaba", "abc", edges=["a", "aa", "a" * 60000], big=2)
def _(r, big):
    part = word(r, r.choice((1, 7, 1000)) if big else r.randint(1, 4), "ab")
    s = (
        (part * (150000 // len(part) + 1))[: r.randint(100000, 150000)]
        if big
        else part * r.randint(1, 4) + word(r, r.randint(0, 2), "ab")
    )
    return text(s + part)


@problem(
    "COUNT_DIFFERENT_PARTS",
    "2\nabababc",
    "3\nabc",
    edges=["1\na", "100000\n" + "a" * 200000, "1\n" + "ab" * 50000],
    big=2,
)
def _(r, big):
    n = pick(r, big, 14, 200000)
    k = r.choice((12, 15, 50000)) if big else r.randint(1, n)
    return text([k], word(r, n, "ab"))


@problem(
    "COMPLETE_PALINDROME",
    "abcb",
    "level",
    "abc",
    edges=["a", "ab", "a" * 100000, "a" * 100000 + "b"],
    big=2,
)
def _(r, big):
    half = word(r, 100000 if big else r.randint(1, 6), "ab")
    return text(word(r, r.randint(0, 50000 if big else 3), "ab") + half + half[::-1])


@problem(
    "LONGEST_PALINDROME",
    "banana",
    "abc",
    edges=[
        "z\n",
        "abba\n",
        "a" * 100000 + "\n",
        "a" * 40000 + "b" + "a" * 50000 + "\n",
    ],
)
def _(r, big):
    n = pick(r, big, 12, 45000)
    s = word(r, n, "ab")
    if big or r.random() < 0.4:
        s += s[: r.randint(1, n)][::-1]
    return s + "\n"


@problem(
    "LONGEST_REPEAT",
    "banana",
    "abc",
    edges=["a", "aa", "a" * 100000, "ab" * 40000 + "c"],
    big=2,
)
def _(r, big):
    s = word(r, 50000 if big else r.randint(1, 12), r.choice(("ab", "abc")))
    return text(s + (s[1000:1700] if big else ""))


@problem(
    "ALTERNATING_SUM",
    "5 4\n1 2 3 4 5\n2 1 5\n2 2 4\n1 3 0\n2 2 4",
    edges=["1 1\n1000000000\n2 1 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 8, 35000)
    top = BILLION if big else 9
    rows = [
        [2, *span(r, n)]
        if r.random() < 0.5
        else [1, r.randint(1, n), r.randint(0, top)]
        for _ in range(q - 1)
    ]
    return text([n, q], ints(r, n, 0, top), *rows, [2, *span(r, n)])


@problem(
    "INVERSIONS",
    "5\n2 4 1 3 5",
    "4\n4 3 2 1",
    edges=["1\n1\n", "5\n7 7 7 7 7\n", text([100000], range(100000, 0, -1))],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    return text([n], ints(r, n, 1, 10**5 if big else 9))


@problem(
    "RANGE_MIN_UPDATE",
    "4 4\n5 3 8 6\n2 1 4\n1 2 9\n2 1 4\n2 2 3",
    "1 1\n-7\n2 1 1",
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 50000), pick(r, big, 9, 50000)
    top = BILLION if big else 9
    rows = [
        [2, *span(r, n)]
        if r.random() < 0.5
        else [1, r.randint(1, n), r.randint(-top, top)]
        for _ in range(q - 1)
    ]
    return text([n, q], ints(r, n, -top, top), *rows, [2, *span(r, n)])


@problem(
    "LEAVING_CIRCLE",
    "5\n4 8 15 16 23\n3 1 3 2 1",
    "1\n9\n1",
    edges=["3\n1 2 3\n3 2 1\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 30000)
    return text(
        [n],
        ints(r, n, 1, BILLION if big else 20),
        [r.randint(1, left) for left in range(n, 0, -1)],
    )


@problem(
    "COUNT_BELOW",
    "5 3\n4 1 5 1 3\n1 5 3\n2 3 1\n4 5 0",
    edges=["1 1\n5\n1 1 5\n"],
    big=1,
)
def _(r, big):
    n, q = (20000, 20000) if big else (r.randint(1, 9), r.randint(1, 6))
    top = BILLION if big else 6
    return text(
        [n, q],
        ints(r, n, -top, top),
        *[[*span(r, n), r.randint(-top, top)] for _ in range(q)],
    )


@problem(
    "RANGE_ASSIGN",
    "6 5\n1 2 5 7\n2 1 3\n1 3 3 2\n2 3 3\n2 1 6",
    edges=["1 1\n2 1 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 40000), pick(r, big, 9, 35000)
    rows = [
        [1, *span(r, n), r.randint(0, BILLION if big else 9)]
        if r.random() < 0.5
        else [2, *span(r, n)]
        for _ in range(q - 1)
    ]
    return text([n, q], *rows, [2, *span(r, n)])


@problem(
    "FIND_KTH_FREE", "5 6\n1 2\n1 2\n2 2\n1 2\n1 4\n1 2", edges=["1 2\n1 1\n1 1"], big=1
)
def _(r, big):
    n, q = pick(r, big, 8, 30000), pick(r, big, 10, 40000)
    return text(
        [n, q],
        [1, r.randint(1, n)],
        *[
            [1 if r.random() < 0.6 else 2, r.randint(1, max(1, n * 2 // 3))]
            for _ in range(q - 1)
        ],
    )


@problem(
    "RANGE_ADD_SUM",
    "5 4\n1 2 3 4 5\n2 1 5\n1 2 4 10\n2 1 3\n2 5 5",
    "1 1\n-7\n2 1 1",
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 50000), pick(r, big, 9, 50000)
    top = 10**6 if big else 9
    rows = [
        [2, *span(r, n)] if r.random() < 0.5 else [1, *span(r, n), r.randint(-top, top)]
        for _ in range(q - 1)
    ]
    return text([n, q], ints(r, n, -top, top), *rows, [2, *span(r, n)])


@problem(
    "BEST_RANGE_UPDATES",
    "5 3\n1 2 -3 5 -1\n3 1\n4 -9\n2 7",
    edges=["1 2\n5\n1 -5\n1 3\n"],
    big=1,
)
def _(r, big):
    n, q = (25000, 20000) if big else (r.randint(1, 8), r.randint(1, 6))
    top = BILLION if big else 9
    return text(
        [n, q],
        ints(r, n, -top, top),
        *[[r.randint(1, n), r.randint(-top, top)] for _ in range(q)],
    )


@problem(
    "COUNT_LESS_IN_RANGE",
    "6 3\n3 1 4 1 5 9\n1 4 3\n2 6 4\n3 3 0",
    edges=["1 1\n0\n1 1 0"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 6, 30000)
    top = BILLION if big else 9
    return text(
        [n, q],
        ints(r, n, 0, top),
        *[[*span(r, n), r.randint(0, top)] for _ in range(q)],
    )


@problem("RANGE_OR", "5 3\n6 3 7 12 4\n1 3\n2 2\n1 5", edges=["1 1\n0\n1 1"], big=1)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 5, 30000)
    bit = 2 ** r.randrange(29)
    values = [
        x | (bit if r.random() < 0.9 else 0)
        for x in ints(r, n, 0, BILLION // 2 if big else 15)
    ]
    return text(
        [n, q],
        values,
        *[
            span(r, n)
            if r.random() < 0.5 or not big
            else sorted((a := r.randint(1, n), min(n, a + r.randint(0, 9))))
            for _ in range(q)
        ],
    )


@problem(
    "LARGEST_POSITION", "6 3\n3 5 2 5 1 4\n1 6\n3 6\n5 5", edges=["1 1\n7\n1 1"], big=1
)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 5, 30000)
    return text(
        [n, q],
        ints(r, n, 1, r.choice((40, BILLION)) if big else 5),
        *[span(r, n) for _ in range(q)],
    )


@problem("STATIC_RANGE_MIN", "5 3\n4 2 6 1 3\n1 3\n3 5\n3 3", "1 1\n9\n1 1", big=1)
def _(r, big):
    n, q = pick(r, big, 9, 10**5), pick(r, big, 8, 10**5)
    top = 10**6 if big else 9
    return text([n, q], ints(r, n, -top, top), *(span(r, n) for _ in range(q)))


@problem(
    "RANGE_GCD", "5 3\n12 18 6 5 10\n1 3\n4 5\n2 4", edges=["1 1\n7\n1 1\n"], big=1
)
def _(r, big):
    n, q = (25000, 25000) if big else (r.randint(1, 8), r.randint(1, 6))
    a = (
        [r.choice((1, 2, 6)) * 720720 * r.randint(1, 200) for _ in range(n)]
        if big
        else ints(r, n, 1, 24)
    )
    rows = []
    for _ in range(q):
        i = r.randint(1, n)
        rows.append(
            [i, min(n, i + r.randint(0, 40))]
            if big and r.random() < 0.8
            else span(r, n)
        )
    return text([n, q], a, *rows)


@problem(
    "TELEPORTERS",
    "4 3\n2 1 1 4\n1 2\n3 4\n4 100",
    edges=["1 2\n1\n1 0\n1 1000000000\n"],
    big=1,
)
def _(r, big):
    n, q = (25000, 20000) if big else (r.randint(1, 8), r.randint(1, 6))
    to = ints(r, n, 1, n)
    if big:
        order = r.sample(range(1, n + 1), n)
        for a, b in zip(order, order[1:] + order[:1], strict=True):
            to[a - 1] = b
    return text(
        [n, q],
        to,
        *[
            [r.randint(1, n), r.randint(0, BILLION if big or r.random() < 0.3 else 9)]
            for _ in range(q)
        ],
    )


@problem(
    "TRAIN_LINES",
    "9 4 4\n1 4\n3 6\n5 7\n8 9\n1 7\n2 4\n7 8\n8 9",
    edges=[
        "2 1 1\n1 2\n1 2",
        text(
            [40000, 39999, 2],
            *[[i, i + 1] for i in range(1, 40000)],
            [1, 40000],
            [5, 6],
        ),
    ],
    big=1,
)
def _(r, big):
    n, m, q = (100000, 35000, 30000) if big else (r.randint(2, 12), r.randint(1, 7), 5)
    rows = []
    for _ in range(m):
        a = r.randint(1, n - 1)
        rows.append([a, min(n, a + r.randint(1, 30 if big else 4))])
    return text([n, m, q], *rows, *[sorted(pair(r, n)) for _ in range(q)])


@problem(
    "GCD_RANGES",
    "4 4\n4 6 3 6\n1 2 3 5",
    edges=[
        text([100000, 1], [BILLION] * 100000, [BILLION]),
        "1 2\n1\n1 2",
        text([40000, 1], [BILLION] * 40000, [BILLION]),
    ],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 6, 20000)
    base = [2**i for i in range(24)] if big else [1, 2, 3, 4]
    return text(
        [n, q],
        [r.choice(base) * r.choice((1, 3, 5, 6)) for _ in range(n)],
        [r.choice(base) * r.choice((1, 3)) for _ in range(q)],
    )


@problem(
    "SLIDING_WINDOW_MAX",
    "8 3\n1 3 -1 -3 5 3 6 7",
    "3 1\n4 2 9",
    edges=["1 1\n-5\n", "4 4\n1 2 3 4\n", text([100000, 50000], range(100000, 0, -1))],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    top = 10**6 if big else 9
    return text(
        [n, r.choice((100, 50000)) if big else r.randint(1, n)], ints(r, n, -top, top)
    )


@problem(
    "LIMITED_RANGE",
    "6 3\n4 -1 5 2 -7 6",
    "3 2\n-5 -2 -9",
    edges=["1 1\n-1000000000\n", "4 4\n1 1 1 1\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    top = BILLION if big else 9
    return text([n, r.randint(1, n // 20 if big else n)], ints(r, n, -top, top))


@problem(
    "CALM_WEATHER",
    "6 3\n8 5 6 4 9 7",
    "3 0\n1 1 2",
    edges=["1 0\n-5\n", "2 1000000000\n-1000000000 1000000000\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    a, x = [], 0
    for _ in range(n):
        x += r.randint(-1000, 1000) if big else r.randint(-3, 3)
        a.append(x)
    return text([n, r.randint(0, 60000 if big else 7)], a)


@problem(
    "SMOOTH_STRETCH",
    "7 3\n20 22 21 24 25 23 19",
    "3 0\n1 2 3",
    edges=["1 0\n-1000000000", "2 1000000000\n-500000000 500000000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 11, 50000)
    x, a = 0, []
    for _ in range(n):
        x += r.randint(-(10**4 if big else 3), 10**4 if big else 3)
        a.append(x)
    return text([n, r.randint(0, 10**6 if big else 6)], a)


@problem(
    "CROSS_THE_RIVER",
    "6 2\n1 -1 -2 4 -7 3",
    "4 1\n5 -3 -3 2",
    edges=["1 1\n-5", "50000 1\n" + "-1000000000 " * 49999 + "-1000000000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 12, 45000)
    top = BILLION if big else 9
    return text(
        [n, r.randint(1, max(1, n // (50 if big else 2)))],
        ints(r, n, -top, r.choice((0, top))),
    )


@problem(
    "SUM_OF_WINDOW_GAPS",
    "5 3\n1 5 2 8 3",
    "3 1\n4 5 6",
    edges=["1 1\n0", "2 2\n0 1000000000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text(
        [n, r.randint(1, max(1, n // r.choice((1, 100))))],
        ints(r, n, 0, BILLION if big else 12),
    )


@problem(
    "SHORTEST_WITH_NEGATIVES",
    "6 7\n2 -1 5 -3 4 6",
    "3 10\n4 -2 5",
    edges=["1 1\n0", "1 1\n1", "3 3\n1 1 1"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 12, 45000)
    top = BILLION if big else 9
    return text([n, r.randint(1, 10**11 if big else 25)], ints(r, n, -top, top))


@problem(
    "COMMON_BOSS",
    "6 4\n1 1 2 2 3\n4 5\n4 6\n2 5\n3 3",
    edges=[
        "1 1\n\n1 1",
        text([40000, 2], [*range(1, 40000)], [40000, 39999], [1, 40000]),
    ],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 10, 40000), pick(r, big, 6, 35000)
    return text(
        [n, q],
        tree(r, n, "deep" if big else None)[2:],
        *[ints(r, 2, 1, n) for _ in range(q)],
    )


@problem(
    "KTH_ANCESTOR",
    "5 4\n1 1 3 4\n5 1\n5 3\n5 4\n2 1",
    edges=["2 2\n1\n1 1\n2 1\n"],
    big=2,
)
def _(r, big):
    n, q = (25000, 20000) if big else (r.randint(2, 9), r.randint(1, 8))
    parent = tree(r, n, "deep" if big else None)
    return text(
        [n, q],
        parent[2:],
        *[[r.randint(1, n), r.randint(1, n // 3 if big else n)] for _ in range(q)],
    )


@problem(
    "ROUTE_THROUGH",
    "6 3\n1 2\n2 3\n2 4\n4 5\n4 6\n1 5 4\n1 3 6\n5 5 1",
    edges=["1 1\n1 1 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 5, 25000)
    return text(
        [n, q],
        *tree_edges(r, n, r.choice(("deep", "random")) if big else None),
        *[ints(r, 3, 1, n) for _ in range(q)],
    )


@problem(
    "KTH_ON_ROUTE",
    "6 4\n1 2\n2 3\n1 4\n4 5\n4 6\n3 6 1\n3 6 3\n3 6 5\n5 6 4",
    edges=["1 1\n1 1 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 6, 25000)
    return text(
        [n, q],
        *tree_edges(r, n, "deep" if big else None),
        *[[*ints(r, 2, 1, n), r.randint(1, n // (4 if big else 1))] for _ in range(q)],
    )


@problem("TREE_DISTANCE", "5 3\n1 2\n1 3\n3 4\n3 5\n2 5\n4 5\n3 3", "1 1\n1 1", big=1)
def _(r, big):
    n, q = pick(r, big, 9, 50000), pick(r, big, 8, 50000)
    return text(
        [n, q],
        *tree_edges(r, n, r.choice(("deep", "random", "chain")) if big else None),
        *(ints(r, 2, 1, n) for _ in range(q)),
    )


@problem(
    "WORST_ROAD",
    "4 3\n1 2 5\n2 3 9\n2 4 1\n1 3\n1 4\n3 4",
    edges=["2 1\n1 2 7\n2 1\n"],
    big=2,
)
def _(r, big):
    n, q = (15000, 14000) if big else (r.randint(2, 9), r.randint(1, 8))
    rows = [[*e, r.randint(1, BILLION if big else 20)] for e in tree_edges(r, n)]
    return text([n, q], *rows, *[pair(r, n) for _ in range(q)])


@problem(
    "BUSIEST_ROAD",
    "5 3\n1 2\n2 3\n2 4\n4 5\n1 5\n3 4\n5 5",
    edges=["2 1\n2 1\n1 2"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 9, 35000, 2), pick(r, big, 6, 35000)
    return text(
        [n, m],
        *tree_edges(r, n, r.choice(("deep", "random")) if big else None),
        *[ints(r, 2, 1, n) for _ in range(m)],
    )


@problem(
    "IS_BOSS", "5 4\n1 1 3 4\n1 5\n3 5\n2 4\n5 3", edges=["2 2\n1\n1 2\n2 1\n"], big=2
)
def _(r, big):
    n, q = (25000, 20000) if big else (r.randint(2, 9), r.randint(1, 8))
    parent = tree(r, n, "random" if big else None)
    rows = []
    for _ in range(q):
        a, b = pair(r, n)
        if big and r.random() < 0.5 and b != 1:
            a = (
                parent[b]
                if parent[parent[b]] == 0 or r.random() < 0.5
                else parent[parent[b]]
            )
        rows.append([a, b])
    return text([n, q], parent[2:], *rows)


@problem(
    "VISIT_ORDER", "6 4\n1 1 2 2 3\n1 4\n2 2\n3 3\n6 1", edges=["1 1\n\n1 1"], big=1
)
def _(r, big):
    n, q = pick(r, big, 9, 40000), pick(r, big, 6, 35000)
    return text(
        [n, q],
        tree(r, n, "random" if big else None)[2:],
        *[
            [r.randint(1, 60 if big else n), r.randint(1, 500 if big else n)]
            for _ in range(q)
        ],
    )


@problem(
    "TEAM_BONUS",
    "4 5\n1 1 2\n1 2 5\n2 4\n1 1 3\n2 4\n2 3",
    edges=["2 2\n1\n1 2 7\n2 1\n"],
    big=2,
)
def _(r, big):
    n, q = (20000, 20000) if big else (r.randint(2, 8), r.randint(1, 10))
    rows = []
    for _ in range(q):
        x = r.randint(1, n)
        rows.append(
            [1, x, r.randint(1, BILLION if big else 9)] if r.random() < 0.5 else [2, x]
        )
    return text([n, q], tree(r, n)[2:], *rows, [2, 1]).replace(
        f"{n} {q}\n", f"{n} {q + 1}\n", 1
    )


@problem(
    "SUBTREE_MAX",
    "5 5\n3 1 4 1 5\n1 1 3 3\n2 3\n1 5 0\n2 3\n2 1\n2 2",
    edges=["1 1\n0\n\n2 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 35000), pick(r, big, 8, 35000)
    top = BILLION if big else 20
    rows = [
        [1, r.randint(1, n), r.randint(0, top)]
        if r.random() < 0.5
        else [2, r.randint(1, n)]
        for _ in range(q - 1)
    ]
    return text(
        [n, q],
        ints(r, n, 0, top),
        tree(r, n, "random" if big else None)[2:],
        *rows,
        [2, 1],
    )


@problem(
    "ROOT_PATH_SUM",
    "5 5\n1 1 3 3\n1 1 10\n1 3 5\n2 4\n2 2\n2 3",
    edges=["1 2\n\n1 1 1000000000\n2 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 40000), pick(r, big, 9, 40000)
    rows = [
        [1, r.randint(1, n), r.randint(1, BILLION if big else 9)]
        if r.random() < 0.5
        else [2, r.randint(1, n)]
        for _ in range(q - 1)
    ]
    return text(
        [n, q], tree(r, n, "deep" if big else None)[2:], *rows, [2, r.randint(1, n)]
    )


@problem(
    "SUBTREE_SUM",
    "4 4\n10 20 30 40\n1 2\n1 3\n3 4\n2 3\n1 4 5\n2 3\n2 1",
    "1 1\n5\n2 1",
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 50000), pick(r, big, 9, 50000)
    top = BILLION if big else 9
    rows = [
        [2, r.randint(1, n)]
        if r.random() < 0.5
        else [1, r.randint(1, n), r.randint(0, top)]
        for _ in range(q - 1)
    ]
    return text(
        [n, q],
        ints(r, n, 0, top),
        *boss_edges(r, n, r.choice(("deep", "random")) if big else None),
        *rows,
        [2, r.randint(1, n)],
    )


@problem(
    "TOGGLE_LIGHTS",
    "4 5\n1 1 3\n1001\n2 1\n1 3\n2 3\n1 1\n2 1",
    edges=["1 2\n\n0\n1 1\n2 1"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 40000), pick(r, big, 9, 40000)
    return text(
        [n, q],
        tree(r, n, r.choice(("random", "deep")) if big else None)[2:],
        word(r, n, "01"),
        *[[r.randint(1, 2), r.randint(1, n)] for _ in range(q - 1)],
        [2, 1],
    )


@problem(
    "TEAM_BY_SKILLS",
    "4 3\n5 110\n4 011\n3 001\n9 111",
    "2 2\n1 10\n2 10",
    edges=[
        text([12, 12], *[[BILLION, "0" * i + "1" + "0" * (11 - i)] for i in range(12)]),
        "1 1\n1000000000 1",
        "1 1\n1 0",
    ],
    big=2,
)
def _(r, big):
    n, k = (100, 12) if big else (r.randint(1, 7), r.randint(1, 4))
    return text(
        [n, k],
        *[
            [r.randint(1, BILLION if big else 15), word(r, k, "0001" if big else "01")]
            for _ in range(n)
        ],
    )


@problem(
    "PAIR_UP", "4\n0 5 1 7\n5 0 6 2\n1 6 0 3\n7 2 3 0", edges=["2\n0 0\n0 0"], big=3
)
def _(r, big):
    n = r.choice((16, 18)) if big else 2 * r.randint(1, 4)
    fit = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            fit[i][j] = fit[j][i] = r.randint(0, BILLION if big else 12)
    return text([n], *fit)


@problem(
    "TASK_FINES",
    "3\n3 3 5\n2 2 1\n4 9 2",
    "2\n1 5 9\n2 5 9",
    edges=["1\n5 1 10000", "18\n" + "10000 1 10000\n" * 18],
    big=2,
)
def _(r, big):
    n = pick(r, big, 6, 18)
    top = 10**4 if big else 8
    return text(
        [n],
        *[
            [r.randint(1, max(1, top // 4)), r.randint(1, top), r.randint(1, top)]
            for _ in range(n)
        ],
    )


@problem(
    "TRAVELLING_SALESMAN",
    "4\n0 10 15 20\n10 0 35 25\n15 35 0 30\n20 25 30 0",
    "2\n0 3\n4 0",
    big=4,
)
def _(r, big):
    n = pick(r, big, 7, 15, 2)
    top = 10**8 if big else 20
    return text(
        [n], *([0 if i == j else r.randint(0, top) for j in range(n)] for i in range(n))
    )


@problem(
    "ELEVATOR",
    "4 10\n4 8 6 1",
    "3 5\n5 5 5",
    edges=["1 1\n1\n", text([20, 10**9], [5 * 10**8] * 20)],
    big=3,
)
def _(r, big):
    n = pick(r, big, 7, 20)
    w = r.randint(10**8, BILLION) if big else r.randint(3, 15)
    return text([n, w], ints(r, n, 1, w if r.random() < 0.3 else w // 2 + 1))


@problem(
    "DOMINO_TILINGS",
    "2 3",
    "3 3",
    edges=["1 1\n", "1 2\n", "4 7\n", "10 1000\n", "9 1000\n", "9 999\n", "1 1000\n"],
)
def _(r, big):
    return text(
        [
            r.randint(8, 10) if big else r.randint(1, 4),
            r.randint(900, 1000) if big else r.randint(1, 5),
        ]
    )


@problem("SHORTEST_SUPERTEXT", "3\ncde\nabc\neab", "2\nxy\nab", edges=["1\na"], big=1)
def _(r, big):
    n = pick(r, big, 5, 12)
    words = []
    while len(words) < n:
        w = word(
            r, r.randint(12, 20) if big else r.randint(2, 4), "ab" if big else "abc"
        )
        if not any(w in x or x in w for x in words):
            words.append(w)
    return text([n], *words)


@problem(
    "BIG_KNAPSACK",
    "3 1000000000\n600000000 5\n500000000 3\n500000000 3",
    "1 5\n6 100",
    big=4,
)
def _(r, big):
    n = pick(r, big, 8, 100)
    top = BILLION if big else 15
    w = r.randint(top // 2, top) if big else r.randint(1, 40)
    heaviest = r.choice((top, top // 20)) if big else top
    return text(
        [n, w],
        *([r.randint(1, heaviest), r.randint(1, 100 if big else 9)] for _ in range(n)),
    )


@problem(
    "LONGEST_TOUR",
    "4 4 10\n1 2 3\n2 3 3\n3 4 3\n1 4 5",
    "3 2 5\n1 2 4\n2 3 4",
    edges=["2 1 1\n1 2 1\n", "3 1 9\n1 2 1\n"],
)
def _(r, big):
    n, m = (1000, 5000) if big else (r.randint(2, 7), r.randint(1, 11))
    rows = []
    for i in range(m):
        a = r.randint(1, n - 1) if i >= n - 1 or not big else i + 1
        b = min(n, a + (r.randint(1, 6) if i >= n - 1 or not big else 1))
        rows.append([a, b, r.randint(1, 10**6 if big else 6)])
    return text([n, m, r.randint(10**8, 4 * 10**8) if big else r.randint(1, 25)], *rows)


@problem(
    "CHEAPEST_GIFTS",
    "4 10\n8 6\n5 4\n9 7\n4 3",
    "2 9\n1 4\n1 4",
    edges=["1 1\n1000000000000 5000", "200 5000\n" + "1000000000000 25\n" * 200],
    big=2,
)
def _(r, big):
    n, v = (200, 5000) if big else (r.randint(1, 9), r.randint(1, 20))
    return text(
        [n, v],
        *[
            [r.randint(1, 10**12 if big else 15), r.randint(1, 200 if big else 9)]
            for _ in range(n)
        ],
    )


@problem(
    "FEWEST_BOOSTS",
    "4 14\n5 2\n6 1\n4 3\n7 2",
    "2 3\n9 1\n9 1",
    edges=["1 1\n1 1", "1 5\n9 5"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 2000)
    top = 10**12 if big else 12
    rows = [sorted(ints(r, 2, 1, top), reverse=True) for _ in range(n)]
    return text(
        [n, min(10**15, r.randint(sum(s for _, s in rows), sum(t for t, _ in rows)))],
        *rows,
    )


@problem(
    "LONG_LCS",
    "abcde\nxaxcxexx",
    "ab\ncd",
    edges=["a\na\n", "a" * 1000 + "\n" + "ab" * 400 + "\n"],
)
def _(r, big):
    letters = LOWER if big else "abc"
    n, m = (1000, 18000) if big else (r.randint(1, 8), r.randint(1, 12))
    return (
        word(r, n, letters)
        + "\n"
        + (
            word(r, m, letters)
            if not big
            else word(r, 14, letters[:20]) * r.choice((50000, 700))
        )
        + "\n"
    )


@problem(
    "LIS_LIVE",
    "7\n3 1 4 1 5 9 2",
    "3\n5 5 5",
    edges=["1\n0", text([40000], range(40000)), "3\n3 2 1"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 12, 45000)
    return text(
        [n],
        [
            x + i * r.choice((0, 20000))
            for i, x in enumerate(ints(r, n, -BILLION // 9, BILLION // 9))
        ]
        if big
        else ints(r, n, -5, 5),
    )


@problem(
    "TWO_CURRENCIES",
    "3 10\n6 5\n7 9\n4 2",
    "2 0\n1 3\n1 4",
    edges=[
        "1 1000000000000000\n10000000000000 100",
        "100 0\n" + "10000000000000 100\n" * 100,
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 100)
    top = 10**13 if big else 12
    return text(
        [n, r.randint(0, top * n // 2)],
        *[[r.randint(1, top), r.randint(1, 100 if big else 9)] for _ in range(n)],
    )


@problem(
    "TAKE_STONES", "10 3\n1 3 4", "4 1\n2", edges=["1 1\n1\n", "100000 1\n100000\n"]
)
def _(r, big):
    n = pick(r, big, 25, 10**5)
    k = 50 if big else r.randint(1, min(4, n))
    return text([n, k], r.sample(range(1, (400 if big else min(n, 9)) + 1), k))


@problem("LAST_STONE_LOSES", "4\n1\n2\n3\n5", edges=["3\n100000\n99999\n99996"], big=1)
def _(r, big):
    t = pick(r, big, 8, 1000)
    return text([t], *[[r.randint(1, 10**5 if big else 30)] for _ in range(t)])


@problem("STONE_GAME", "4\n1 5 233 7", "3\n1 5 2", edges=["1\n-9\n", "2\n4 4\n"], big=3)
def _(r, big):
    n = pick(r, big, 9, 1000)
    top = BILLION if big else 9
    return text([n], ints(r, n, -top, top))


@problem(
    "COIN_BOARD_GAME",
    "2 3\n0 4 -1\n2 5 3",
    "1 1\n7",
    edges=["1 3\n1 2 3\n", "2 1\n0\n-5\n"],
    big=1,
)
def _(r, big):
    n, m = (200, 180) if big else ints(r, 2, 1, 5)
    top = 10**6 if big else 9
    return text([n, m], *[ints(r, m, -top, top) for _ in range(n)])


@problem(
    "QUEEN_TO_CORNER",
    "4\n1 2\n3 3\n5 3\n0 7",
    edges=["3\n1000 1000\n1000 618\n377 610"],
    big=2,
)
def _(r, big):
    t, top = pick(r, big, 9, 1000), 1000 if big else 9
    rows = []
    for _ in range(t):
        y = r.randint(1, top)
        rows.append(r.sample([y, min(top, int(y * 0.6180339887) + r.randint(0, 1))], 2))
    return text([t], *rows)


@problem("DIVISOR_GAME", "4\n1\n2\n3\n12", edges=["3\n50000\n49999\n32768"], big=1)
def _(r, big):
    t = pick(r, big, 8, 1000)
    return text([t], *[[r.randint(1, 50000 if big else 70)] for _ in range(t)])


@problem(
    "GRID_COIN_RACE",
    "2 3\n0 5 1\n3 2 4",
    "1 4\n9 1 2 3",
    edges=["1 1\n7", "2 2\n0 -5\n-6 -7"],
    big=2,
)
def _(r, big):
    n, m = (220, 230) if big else ints(r, 2, 1, 5)
    top = 10**6 if big else 9
    return text([n, m], *[ints(r, m, -top, top) for _ in range(n)])


@problem(
    "COUNT_ANAGRAMS", "banana", "abc", edges=["a\n", "zzzz\n", "a" * 100000 + "\n"]
)
def _(r, big):
    return word(r, pick(r, big, 8, 10**5), LOWER if big else "abcd") + "\n"


@problem(
    "GRID_ROUTES_BIG",
    "3\n2 3 1 1\n4 4 4 0\n0 5 0 2",
    edges=["1\n0 0 0 0", text([1], [10**6, 10**6, 5 * 10**5, 5 * 10**5])],
    big=1,
)
def _(r, big):
    t, top = (8000, 10**6) if big else (r.randint(1, 6), 40)
    rows = []
    for x, y in [ints(r, 2, 0, top) for _ in range(t)]:
        rows.append([x, y, r.randint(0, x), r.randint(0, y)])
    return text([t], *rows)


@problem("ROUND_TABLE", "2", "3", edges=["4", "1000000"])
def _(r, big):
    return text([r.randint(2, 10**6 if big else 60)])


@problem(
    "BINOMIAL",
    "4\n5 2\n10 0\n3 4\n100 50",
    edges=["4\n0 0\n1000000 500000\n1000000 1000000\n0 1000000\n"],
    big=1,
)
def _(r, big):
    t, top = pick(r, big, 9, 50000), 10**6 if big else 60
    rows = [ints(r, 2, 0, top) for _ in range(t)]
    return text(
        [t], *(sorted(row, reverse=True) if r.random() < 0.9 else row for row in rows)
    )


@problem(
    "SHARE_CANDY",
    "3\n5 2 1\n3 3 0\n4 3 2",
    edges=["4\n0 1 0\n0 1 1\n1000000 1000000 0\n1000000 1000000 1\n"],
)
def _(r, big):
    t = pick(r, big, 5, 1000)
    if big:
        rows = [
            [
                r.randint(500000, 10**6),
                k := r.randint(1, 10**6),
                r.randint(0, 10**6 // k),
            ]
            for _ in range(t)
        ]
    else:
        rows = [[r.randint(0, 9), r.randint(1, 5), r.randint(0, 2)] for _ in range(t)]
    return text([t], *rows)


@problem(
    "CATALAN_BRACKETS",
    "3\n(",
    "2\n)",
    edges=["1\n()\n", "3\n(((\n", "2\n(((\n", "1000000\n(\n"],
)
def _(r, big):
    n = pick(r, big, 7, 10**6)
    row, height, opened = "", 0, 0
    for _ in range(r.randint(1, 90000 if big else 2 * n)):
        c = "(" if opened < n and (height == 0 or r.random() < 0.5) else ")"
        opened += c == "("
        height += 1 if c == "(" else -1
        row += c
    if r.random() < 0.15:
        row = ")" + row[1:]
    return text([n], row)


@problem(
    "SHARE_WITH_MINIMUM",
    "7 3\n1 2 0",
    "3 2\n2 2",
    edges=["0 1\n0", "0 1\n1", "1000000 1\n1000000"],
    big=2,
)
def _(r, big):
    if big:
        k = r.choice((40000, 100))
        least = ints(r, k, 0, 10**6 // k)
        n = 10**6 - r.randint(0, 9)
    else:
        k = r.randint(1, 4)
        least = ints(r, k, 0, 3)
        n = max(0, sum(least) + r.randint(-1, 7))
    return text([n, k], least)


@problem(
    "NEVER_IN_DEBT",
    "4 1 1",
    "3 0 2",
    edges=["1 0 0", "1 0 1", "1000000 0 0", "1000000 1000000 0", "2 5 5"],
    big=3,
)
def _(r, big):
    if big:
        n, k = 10**6 - r.randint(0, 9), r.randint(0, 1000)
        e = k + r.randint(0, 500) * 2 + n % 2
    else:
        n, k, e = r.randint(1, 16), r.randint(0, 5), r.randint(0, 6)
    return text([n, k, e])


@problem("SECRET_GIFTS", "3", "4", edges=["1\n", "2\n", "1000000\n"])
def _(r, big):
    return text([r.randint(1, 10**6 if big else 7)])


@problem(
    "DIVISIBLE_BY_ANY",
    "20 2\n2 3",
    "10 1\n11",
    edges=[
        text([10**18, 15], PRIMES[:15]),
        text([10**18, 15], PRIMES[-15:]),
        "1 1\n2\n",
        "1000 5\n2 3 5 7 11\n",
    ],
    big=3,
)
def _(r, big):
    k = pick(r, big, 5, 15)
    return text(
        [r.randint(1, 10**18 if big else 400), k],
        r.sample(PRIMES if big else PRIMES[:8], k),
    )


@problem(
    "COPRIME_COUNT",
    "3\n10 6\n7 1\n12 5",
    edges=[
        "4\n1 1\n1 1000000000000\n1000000000000000000 200560490130\n1000000000000000000 999999999989\n"
    ],
)
def _(r, big):
    t = pick(r, big, 5, 100)
    a, b = (10**18, 10**12) if big else (60, 60)
    return text([t], *[[r.randint(1, a), r.randint(1, b)] for _ in range(t)])


@problem(
    "SURJECTIONS",
    "3 2",
    "4 4",
    "2 3",
    edges=["1 1", "1000000000 1", "1000000000 100000"],
    big=2,
)
def _(r, big):
    return text(
        [r.randint(1, BILLION if big else 12), r.randint(1, 10**5 if big else 6)]
    )


@problem(
    "COPRIME_PAIRS",
    "4\n2 3 4 9",
    "3\n1 1 5",
    edges=["1\n1\n", "2\n1000000 1000000\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 80000)
    return text([n], ints(r, n, 1, 10**6 if big else 20))


@problem(
    "SQUARE_FREE_COUNT",
    "12",
    "50",
    edges=["1", "4", "1000000", "1000000000000", "999999999999"],
    big=2,
)
def _(r, big):
    return text([r.randint(10**11, 10**12) if big else r.randint(1, 3000)])


@problem(
    "LIMITED_CANDY",
    "5 3\n2 3 1",
    "4 2\n1 1",
    edges=["0 1\n0", "1 1\n0", "1000000000 16\n" + "1000000000 " * 15 + "1000000000"],
    big=3,
)
def _(r, big):
    k = pick(r, big, 5, 16)
    c = ints(r, k, 0, 10**8 if big else 6)
    return text([r.randint(0, min(BILLION, sum(c))), k], c)


@problem(
    "BLOCKED_ROUTES",
    "3 4 2\n2 2\n1 4",
    "2 2 2\n1 2\n2 1",
    edges=["1 1 0", "100000 100000 0", "1 5 1\n1 3"],
    big=2,
)
def _(r, big):
    h, w = (10**5, r.randint(50000, 10**5)) if big else ints(r, 2, 1, 6)
    cells = set()
    for _ in range(1000 if big else r.randint(0, 4)):
        y = r.randint(1, h)
        cells.add(
            (
                y,
                max(1, min(w, y * w // h + r.randint(-300, 300)))
                if big
                else r.randint(1, w),
            )
        )
    cells -= {(1, 1), (h, w)}
    cells = r.sample(sorted(cells), len(cells))
    return text([h, w, len(cells)], *cells)
