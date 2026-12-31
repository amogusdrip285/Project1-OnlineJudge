"""Test inputs of the problems of level 1."""

from .common import (
    BILLION,
    LOWER,
    grid,
    ints,
    pair,
    pick,
    problem,
    put,
    span,
    text,
    word,
)


@problem("BIT_STRINGS", "3", "1", edges=["18", "2"], big=1)
def _(r, big):
    return text([r.randint(1, 17 if big else 7)])


@problem(
    "SIGNS_TARGET",
    "5 3\n1 1 1 1 1",
    "2 5\n1 2",
    edges=["1 0\n0", "1 -7\n7", "20 0\n" + "0 " * 19 + "0", "20 0\n" + "1 " * 19 + "1"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 7, 20)
    a = ints(r, n, 0, r.choice((50, 10**7)) if big else 4)
    return text([n, sum(x * r.choice((-1, 1)) for x in a)], a)


@problem(
    "TOWER_OF_HANOI",
    "2",
    "3",
    edges=[f"{n}\n" for n in (1, 4, 5, 8, 11, 14, 15)],
    big=0,
)
def _(r, big):
    return text([r.randint(1, 10)])


@problem(
    "SUBSET_SUM_COUNT",
    "4 5\n1 4 5 0",
    "3 0\n1 -1 2",
    edges=[
        "1 0\n0\n",
        "1 7\n3\n",
        f"18 0\n{'0 ' * 17}0\n",
        f"18 9\n{'1 ' * 17}1\n",
        "10 10000000000\n" + " ".join(["1000000000"] * 10) + "\n",
    ],
)
def _(r, big):
    n = pick(r, big, 9, 18)
    limit = r.choice((4, 20, BILLION))
    a = ints(r, n, -limit, limit)
    return text([n, sum(x for x in a if r.random() < 0.5)], a)


@problem(
    "N_QUEENS", "4", "1", edges=[f"{n}\n" for n in (2, 3, 5, 6, 7, 8, 9, 10)], big=0
)
def _(r, big):
    return text([r.randint(1, 8)])


@problem(
    "JOSEPHUS",
    "7 3",
    "1 10",
    edges=["10 1\n", "1000000 1\n", "1000000 2\n", "1000000 1000000000\n", "2 2\n"],
    big=1,
)
def _(r, big):
    return text([pick(r, big, 30, 10**6), r.randint(1, BILLION if big else 40)])


@problem(
    "ALL_BRACKETS", "3", "1", edges=[f"{n}\n" for n in (2, 4, 5, 6, 7, 8, 9)], big=0
)
def _(r, big):
    return text([r.randint(1, 8)])


@problem(
    "CHOOSE_TEAM",
    "4 2",
    "3 3",
    edges=["1 1\n", "14 7\n", "14 1\n", "14 14\n", "10 5\n"],
    big=0,
)
def _(r, big):
    return text(span(r, 10)[::-1])


@problem("WRITE_AS_SUM", "4", "1", edges=["2\n", "7\n", "12\n", "20\n"], big=0)
def _(r, big):
    return text([r.randint(1, 18)])


@problem(
    "WORD_IN_GRID",
    "3 4\nabce\nsfcs\nadee\nsee",
    "2 2\nab\nba\naba",
    edges=[
        "1 1\na\na",
        "1 1\na\nb",
        "6 6\n" + "aaaaaa\n" * 6 + "a" * 12,
        "1 2\naa\naaa",
    ],
)
def _(r, big):
    n, m = (6, 6) if big else ints(r, 2, 1, 4)
    return text(
        [n, m],
        *grid(r, n, m, "abc", [3, 1, 1]),
        word(r, r.randint(8, 12) if big else r.randint(1, 5), "aaabc"),
    )


@problem("GRAY_CODE", "2", "3", edges=["1", "16"], big=1)
def _(r, big):
    return text([r.randint(1, 15 if big else 6)])


@problem(
    "PALINDROME_SPLITS",
    "aab",
    "level",
    edges=["a", "a" * 14, "abababababababab", "abcdefghijklmnop"],
)
def _(r, big):
    return text(word(r, 16 if big else r.randint(1, 8), "abc" if big else "ab"))


@problem(
    "MUSEUM_TOUR",
    "3 3\n...\n...\n...",
    "2 2\n..\n..",
    "3 4\n....\n..#.\n....",
    edges=[
        "1 2\n..",
        "2 1\n.\n.",
        "5 5\n.....\n.....\n.....\n.....\n.....",
        "1 3\n.#.",
    ],
    big=3,
)
def _(r, big):
    n, m = (5, 6) if big else r.choice(((1, 3), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4)))
    rows = ["." * m] * n
    for _ in range(r.randint(1, 3) if big else r.randint(0, 2)):
        y, x = r.randrange(n), r.randrange(m)
        if 0 < y + x < n + m - 2:
            rows[y] = put(rows[y], x, "#")
    return text([n, m], *rows)


@problem(
    "SUDOKU",
    "53..7....\n6..195...\n.98....6.\n8...6...3\n4..8.3..1\n7...2...6\n.6....28.\n...419..5\n....8..79",
    edges=[
        "8........\n..36.....\n.7..9.2..\n.5...7...\n....457..\n...1...3.\n..1....68\n..85...1.\n.9....4..",
        "1.......2\n.9.4...5.\n..6...7..\n.5.9.3...\n....7....\n...85..4.\n7.....6..\n.3...9.8.\n..2.....1",
    ],
    big=4,
)
def _(r, big):
    base = r.choice(
        [
            "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79",
            "..............3.85..1.2.......5.7.....4...1...9.......5......73..2.1........4...9",
            "4.....8.5.3..........7......2.....6.....8.4......1.......6.3.7.5..2.....1.4......",
        ]
        if big
        else [
            "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79"
        ]
    )
    digits = "".join(r.sample("123456789", 9))
    lines = [3 * b + k for b in r.sample(range(3), 3) for k in r.sample(range(3), 3)]
    a = [
        base[9 * y : 9 * y + 9].translate(str.maketrans("123456789", digits))
        for y in lines
    ]
    return text(*(map("".join, zip(*a, strict=True)) if r.random() < 0.5 else a))


@problem(
    "PREVIOUS_PERMUTATION",
    "4\n2 1 3 4",
    "3\n1 2 3",
    edges=["1\n1", "2\n2 1", "5\n5 1 2 3 4"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 7, 40000)
    a = r.sample(range(1, n + 1), n)
    cut = r.randrange(n)
    return text([n], a[:cut] + sorted(a[cut:]))


@problem("APPLY_ORDER", "5\n2 3 1 4 5", "1\n1", edges=["2\n2 1"], big=1)
def _(r, big):
    n = pick(r, big, 8, 50000)
    return text([n], r.sample(range(1, n + 1), n))


@problem(
    "NEXT_PERMUTATION",
    "3\n1 3 2",
    "3\n3 2 1",
    edges=[
        "1\n1\n",
        "2\n1 2\n",
        text([1000], range(1000, 0, -1)),
        text([50000], [1, *range(50000, 1, -1)]),
    ],
    big=1,
)
def _(r, big):
    n = pick(r, big, 7, 50000)
    p = r.sample(range(1, n + 1), n)
    cut = r.randint(0, n)
    return text([n], p[:cut] + sorted(p[cut:], reverse=True))


@problem(
    "ASSIGN_JOBS", "3\n9 2 7\n6 4 3\n5 8 1", "2\n1 2\n1 100", edges=["1\n5\n"], big=4
)
def _(r, big):
    n = pick(r, big, 5, 8)
    return text([n], *(ints(r, n, 1, 1000 if big else 9) for _ in range(n)))


@problem(
    "ALL_ORDERS",
    "aba",
    "xy",
    edges=["a\n", "zzzzzzz\n", "gfedcba\n", "banana\n"],
    big=0,
)
def _(r, big):
    return word(r, r.randint(1, 6), LOWER[:4]) + "\n"


@problem(
    "PERMUTATION_NUMBER",
    "3\n2 1 3",
    "4\n4 3 2 1",
    edges=[
        "1\n1\n",
        text([20], list(range(20, 0, -1))),
        text([20], list(range(1, 21))),
    ],
)
def _(r, big):
    n = 20 if big else r.randint(1, 7)
    return text([n], r.sample(range(1, n + 1), n))


@problem("PRIME_RING", "6", "4", edges=["2", "8", "10", "12"], big=0)
def _(r, big):
    return text([2 * r.randint(1, 4)])


@problem(
    "KTH_PERMUTATION",
    "3 4",
    "4 24",
    edges=["1 1", "9 200000", "20 2432902008176640000", "20 1", "13 6227020800"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 7, 20)
    size = 1
    for i in range(2, n + 1):
        size *= i
    return text([n, r.randint(1, size)])


@problem(
    "PHOTO_ROW", "3 1\n1 2", "2 1\n2 1", edges=["1 0", "9 0", "4 2\n1 2\n3 4"], big=3
)
def _(r, big):
    n = pick(r, big, 6, 9, 2)
    m = r.randint(3, 20) if big else r.randint(0, 5)
    return text([n, m], *[pair(r, n) for _ in range(m)])


@problem(
    "LARGEST_DIVISIBLE",
    "1234 4",
    "35 2",
    "100 7",
    edges=["0 5", "7 7", "999999999 10000", "987654321 9973", "100000000 10"],
    big=3,
)
def _(r, big):
    return text(
        [
            r.randint(10**8, BILLION - 1) if big else r.randint(0, 3000),
            r.randint(1, r.choice((50, 10**4))) if big else r.randint(1, 15),
        ]
    )


@problem(
    "RANGE_SUM",
    "5 3\n1 2 3 4 5\n1 5\n2 4\n3 3",
    "3 2\n-5 10 -7\n1 3\n2 3",
    edges=["1 1\n-1000000000\n1 1\n"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 10**5), pick(r, big, 6, 10**5)
    a = [BILLION] * n if big and r.random() < 0.5 else ints(r, n, -999, 999)
    if big:
        a[: n // 20] = ints(r, n // 20, 9 * 10**8, BILLION)
    return text([n, q], a, *(span(r, n) for _ in range(q)))


@problem(
    "BALANCE_POINT",
    "5\n1 7 3 6 2",
    "3\n1 2 3",
    edges=["1\n5\n", "3\n4 1 -1\n", "3\n1 -1 4\n", "4\n0 0 0 0\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000)
    top = BILLION if big else 3
    a = ints(r, n, -top, top)
    i = r.randrange(n)
    if big:
        a[i:] = [a[i], *r.sample(a[:i], i)][: n - i]
        n = len(a)
    return text([n], a)


@problem("RANGE_XOR", "5 3\n1 2 3 4 5\n1 3\n2 2\n1 5", edges=["1 1\n0\n1 1"], big=1)
def _(r, big):
    n, q = pick(r, big, 8, 30000), pick(r, big, 5, 30000)
    return text(
        [n, q], ints(r, n, 0, BILLION if big else 15), *[span(r, n) for _ in range(q)]
    )


@problem(
    "LETTERS_IN_RANGE",
    "banana\n3\n1 6 a\n2 3 b\n3 5 n",
    edges=["a\n2\n1 1 a\n1 1 z"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 9, 50000), pick(r, big, 5, 30000)
    letters = LOWER if big else "abc"
    return text(
        word(r, n, letters), [q], *[[*span(r, n), r.choice(letters)] for _ in range(q)]
    )


@problem(
    "MAX_SUBARRAY",
    "9\n-2 1 -3 4 -1 2 1 -5 4",
    "3\n-4 -2 -7",
    edges=["1\n-1000000000\n", "4\n1 2 3 4\n", text([100000], [BILLION] * 100000)],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    return text([n], ints(r, n, -9999, 9999) if big else ints(r, n, -9, 9))


@problem(
    "RECTANGLE_SUM",
    "3 3 2\n1 2 3\n4 5 6\n7 8 9\n1 1 3 3\n2 2 3 3",
    "1 2 1\n5 -5\n1 1 1 2",
    edges=["1 1 1\n1000000\n1 1 1 1\n"],
    big=1,
)
def _(r, big):
    n, m = (300, 300) if big else ints(r, 2, 1, 6)
    limit = 10**6 if big else 9
    rows = [ints(r, m, -limit, limit) for _ in range(n)]
    q = pick(r, big, 6, 50000)
    asked = []
    for _ in range(q):
        (r1, r2), (c1, c2) = span(r, n), span(r, m)
        asked.append([r1, c1, r2, c2])
    return text([n, m, q], *rows, *asked)


@problem(
    "SUBARRAYS_WITH_SUM",
    "5 5\n2 3 -3 5 0",
    "3 0\n0 0 0",
    edges=["1 4\n4\n", "1 0\n4\n", "3 -3\n-1 -2 -3\n"],
)
def _(r, big):
    n = pick(r, big, 12, 50000)
    top = 2 if not big or r.random() < 0.5 else BILLION
    a = ints(r, n, -top, top)
    i, j = span(r, n)
    return text([n, sum(a[i - 1 : j])], a)


@problem(
    "DIVISIBLE_RANGES",
    "5 3\n1 2 3 4 5",
    "3 5\n-5 2 3",
    edges=["1 1\n7\n", "1 10\n7\n", "3 1000000\n0 0 0\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 12, 50000)
    return text(
        [n, r.randint(1, 1000 if big else 6)],
        ints(r, n, -BILLION if big else -9, BILLION if big else 9),
    )


@problem(
    "RAIN_WATER",
    "12\n0 1 0 2 1 0 1 3 2 1 2 1",
    "3\n3 0 2",
    edges=[
        "1\n5",
        "3\n1000000000 0 1000000000",
        "50000\n1000000000 " + "0 " * 49998 + "1000000000",
    ],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text([n], ints(r, n, 0, BILLION if big else 6))


@problem(
    "EQUAL_ZEROS_ONES",
    "BBGBGGB",
    "GGG",
    edges=["B", "BG", "BBBBGG", "B" * 50000 + "G" * 50000],
)
def _(r, big):
    return text(
        "".join(
            r.choices(
                "BG", [1, r.choice((1, 1.1, 2))], k=99999 if big else r.randint(1, 12)
            )
        )
    )


@problem(
    "EXCEPT_SELF",
    "4\n1 2 3 4",
    "3\n0 5 2",
    edges=["2\n0 0", "2\n1000000000 999999999", "3\n500000003 2 7"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 40000, 2)
    return text([n], ints(r, n, 1, BILLION if big else 9))


@problem(
    "BEST_SQUARE",
    "3 4 2\n1 2 0 1\n3 4 1 5\n0 1 9 2",
    "1 1 1\n-5",
    edges=["2 2 2\n-1 -2\n-3 -4"],
    big=2,
)
def _(r, big):
    n, m = (250, 260) if big else ints(r, 2, 1, 5)
    top = 1000 if big else 9
    return text(
        [n, m, r.randint(1, min(n, m) // (3 if big else 1))],
        *[ints(r, m, -top, top) for _ in range(n)],
    )


@problem(
    "RANGE_AVERAGE",
    "6 5\n1 6 4 5 7 2",
    "2 9\n8 8",
    edges=["1 0\n0", "1 1\n0", "3 1000000000\n1000000000 1000000000 0"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    top = BILLION if big else 9
    return text([n, r.randint(top // 2, top // 2 + top // 90 + 2)], ints(r, n, 0, top))


@problem(
    "BUSIEST_DAY",
    "3\n1 5\n4 8\n5 6",
    "2\n1 2\n3 4",
    edges=["1\n1000000 1000000\n", "2\n1 1\n1 1\n", "1\n1 1000000\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 7, 30000)
    return text([n], *[span(r, 10**6 if big else 10) for _ in range(n)])


@problem(
    "PAINT_FENCE", "7 3 2\n1 5\n3 7\n5 6", "3 1 0\n2 2", edges=["1 1 1\n1 1"], big=2
)
def _(r, big):
    n, m = pick(r, big, 9, 50000), pick(r, big, 6, 40000)
    if big:
        rows = [[a, min(n, a + r.randint(0, 9))] for a in ints(r, m, 1, n)]
    else:
        rows = [span(r, n) for _ in range(m)]
    return text([n, m, r.randint(1, 6) if big else r.randint(0, min(m, 3))], *rows)


@problem("LIGHT_SWITCHES", "6 2\n1 4\n3 6", edges=["1 1\n1 1", "1 2\n1 1\n1 1"], big=1)
def _(r, big):
    n, m = pick(r, big, 9, 50000), pick(r, big, 6, 40000)
    return text([n, m], *[span(r, n) for _ in range(m)])


@problem(
    "RANGE_ADD",
    "5 2\n1 3 10\n2 5 -4",
    "1 1\n1 1 7",
    edges=[text([50000, 50000], *([[1, 50000, 500000]] * 50000))],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 50000), pick(r, big, 6, 50000)
    limit = 1000 if big else 9
    return text([n, q], *([*span(r, n), r.randint(-limit, limit)] for _ in range(q)))


@problem(
    "GRID_ADD",
    "3 4 2\n1 1 2 3 5\n2 2 3 4 -1",
    edges=[
        "1 1 1\n1 1 1 1 7\n",
        "2 2 1\n1 1 2 2 -3\n",
        text([2, 2, 5000], *[[1, 1, 2, 2, 10**6]] * 5000),
    ],
    big=1,
)
def _(r, big):
    n, m, q = (200, 150, 30000) if big else (*ints(r, 2, 1, 6), r.randint(1, 6))
    rows = []
    for _ in range(q):
        (a, c), (b, d) = span(r, n), span(r, m)
        rows.append(
            [a, b, c, d, r.randint(-(10**6), 10**6) if big else r.randint(-5, 5)]
        )
    return text([n, m, q], *rows)


@problem(
    "HOTEL_GUESTS",
    "3\n1 5\n4 9\n5 7",
    "2\n3 3\n8 8",
    edges=["1\n1000000000 1000000000", "2\n1 2\n3 4", "2\n1 3\n3 4"],
    big=2,
)
def _(r, big):
    n, top = pick(r, big, 8, 25000), BILLION if big else 15
    rows = []
    for a in ints(r, n, 1, top):
        rows.append([a, min(top, a + r.randint(0, top // 9))])
    return text([n], *rows)


@problem(
    "BUILD_THE_WALL",
    "5\n1 3 2 4 1",
    "3\n2 2 2",
    edges=["1\n0", "4\n1000000000 0 1000000000 0"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text([n], ints(r, n, 0, BILLION if big else 7))


@problem("SUNSHADES", "4 5 2\n1 1 3 3\n2 2 4 5", edges=["1 1 1\n1 1 1 1"], big=2)
def _(r, big):
    n, m, k = (
        (500, 500, r.choice((3000, 20000)))
        if big
        else (*ints(r, 2, 1, 6), r.randint(1, 4))
    )
    rows = []
    for _ in range(k):
        (y1, y2), (x1, x2) = span(r, n), span(r, m)
        rows.append([y1, x1, min(y2, y1 + 25), min(x2, x1 + 25)])
    return text([n, m, k], *rows)


@problem(
    "ADD_PROGRESSION",
    "6 2\n2 5 1\n4 6 10",
    edges=["1 1\n1 1 1000", "40000 2000\n" + "1 40000 1000\n" * 2000],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 9, 25000), pick(r, big, 5, 25000)
    return text(
        [n, m], *[[*span(r, n), r.randint(1, 1000 if big else 5)] for _ in range(m)]
    )


@problem(
    "DISTINCT_VALUES",
    "5\n3 1 3 2 1",
    "3\n7 7 7",
    edges=["1\n0\n", text([100000], range(100000)), "4\n1 2 1 2\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    return text([n], ints(r, n, -BILLION, BILLION) if big else ints(r, n, -4, 4))


@problem(
    "RANKING",
    "4\nan 70\nbinh 95\nchi 70\ndung 100",
    "1\nminh 0",
    edges=["3\nb 5\na 5\nc 5\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 20000)
    names = set()
    while len(names) < n:
        names.add(word(r, r.randint(4, 10) if big else r.randint(1, 3)))
    names = sorted(names)
    r.shuffle(names)
    return text([n], *([name, r.randint(0, 1000 if big else 4)] for name in names))


@problem(
    "SMALLEST_GAP",
    "5\n10 3 18 7 25",
    "3\n4 1 4",
    edges=["2\n-1000000000 1000000000\n", "2\n5 6\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 7, 40000, 2)
    a = r.sample(range(-BILLION, BILLION, 5000), n) if big else ints(r, n, -40, 40)
    return text([n], a)


@problem(
    "SORT_STUDENTS",
    "4\nlan 80\nbinh 95\nan 80\nminh 70",
    edges=["1\na 0\n", "3\nab 5\na 5\nabc 5\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 20000)
    names = sorted(
        {
            word(
                r, r.randint(3, 10) if big else r.randint(1, 3), LOWER if big else "abc"
            )
            for _ in range(n)
        }
    )
    r.shuffle(names)
    return text(
        [len(names)], *[[name, r.randint(0, 1000 if big else 3)] for name in names]
    )


@problem("WAITING_LINE", "3\n5 1 3", "1\n9", edges=["2\n7 7\n", "4\n4 3 2 1\n"], big=1)
def _(r, big):
    n = pick(r, big, 6, 50000)
    return text([n], ints(r, n, 1, 10**6 if big else 9))


@problem(
    "RESCUE_BOATS",
    "4 100\n70 50 80 50",
    "3 5\n1 2 2",
    edges=["1 1\n1", "2 1000000000\n1000000000 1", "2 1000000000\n999999999 1"],
    big=1,
)
def _(r, big):
    n, w = pick(r, big, 8, 50000), BILLION if big else r.randint(5, 12)
    return text([n, w], ints(r, n, 1, w if r.random() < 0.5 else w * 2 // 3))


@problem(
    "MEETING_POINT",
    "4\n1 2 9 10",
    "3\n5 5 20",
    edges=["1\n7", "2\n0 1000000000"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text([n], ints(r, n, 0, BILLION if big else 20))


@problem(
    "GIVE_COOKIES",
    "3 2\n1 2 3\n1 1",
    "2 3\n1 2\n1 2 3",
    edges=["1 1\n5\n4", "1 1\n5\n5"],
    big=1,
)
def _(r, big):
    n, m = (40000, 35000) if big else ints(r, 2, 1, 8)
    top = BILLION if big else 9
    return text([n, m], ints(r, n, 1, top), ints(r, m, 1, top))


@problem(
    "SORT_BY_COUNT",
    "7\n4 6 2 6 4 4 9",
    "3\n3 -1 2",
    edges=["1\n0", "4\n5 5 -5 -5"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    top = r.choice((100, BILLION)) if big else 4
    return text([n], ints(r, n, -top, top))


@problem(
    "ACTIVITY_SELECTION",
    "4\n1 4\n3 5\n4 7\n0 9",
    "3\n0 10\n1 2\n2 3",
    edges=["1\n0 1\n", "3\n1 2\n1 2\n1 2\n"],
    big=1,
)
def _(r, big):
    n, top = pick(r, big, 8, 50000), 10**6 if big else 12
    longest = r.choice((3, 1000)) if big else 6
    starts = ints(r, n, 0, top)
    return text([n], *([s, s + r.randint(1, longest)] for s in starts))


@problem(
    "TRAIN_PLATFORMS",
    "3\n10 20\n15 25\n21 30",
    "2\n5 8\n8 9",
    edges=["1\n0 0\n", "3\n1 1\n1 1\n1 1\n"],
    big=1,
)
def _(r, big):
    n, top = pick(r, big, 8, 50000), 10**6 if big else 12
    longest = r.choice((20, 50000)) if big else 5
    starts = ints(r, n, 0, top)
    return text([n], *([s, s + r.randint(0, longest)] for s in starts))


@problem(
    "MERGE_INTERVALS",
    "4\n1 3\n8 10\n2 6\n10 12",
    "2\n1 2\n3 4",
    edges=["1\n0 1000000000\n", "3\n1 9\n2 3\n4 5\n", "2\n3 5\n1 3\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 7, 25000)
    rows = []
    for _ in range(n):
        a = r.randint(0, BILLION - 50000 if big else 25)
        rows.append([a, a + r.randint(1, 40000 if big else 6)])
    return text([n], *rows)


@problem(
    "LARGEST_NUMBER",
    "5\n3 30 34 5 9",
    "2\n10 2",
    edges=["1\n0", "3\n0 0 0", "3\n12 121 1212", "2\n1000000000 1"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 7, 1000)
    return text(
        [n], [r.randint(0, 10 ** r.randint(1, 9 if big else 3)) for _ in range(n)]
    )


@problem(
    "LEAST_LATE",
    "3\n3 5\n2 3\n4 8",
    "2\n1 9\n2 9",
    edges=[
        "5\n" + "1000000000 1\n" * 5,
        "1\n1000000000 1",
        "2\n1000000000 1\n1000000000 1",
    ],
    big=1,
)
def _(r, big):
    n = pick(r, big, 6, 25000)
    top, late = (10**5, BILLION) if big else (6, 15)
    return text([n], *[[r.randint(1, top), r.randint(1, late)] for _ in range(n)])


@problem(
    "LARGEST_TRIANGLE",
    "5\n2 3 4 5 20",
    "3\n1 2 3",
    edges=["3\n1000000000 1000000000 1000000000", "10\n1 2 3 5 8 13 21 34 55 89"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000, 3)
    return text(
        [n], [r.randint(1, 2 ** r.randint(1, 29 if big else 6)) for _ in range(n)]
    )
