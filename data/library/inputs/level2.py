"""Test inputs of the problems of level 2."""

from .common import BILLION, LOWER, brackets, ints, pick, problem, span, text, word


@problem(
    "COUNT_IN_RANGE",
    "5 3\n4 1 7 4 9\n1 4\n5 8\n2 3",
    "1 1\n5\n5 5",
    edges=["2 1\n-1000000000 1000000000\n-1000000000 1000000000\n"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 10**5), pick(r, big, 6, 10**5)
    top = 10**6 if big else 9
    return text(
        [n, q],
        ints(r, n, -top, top),
        *(sorted(ints(r, 2, -top, top)) for _ in range(q)),
    )


@problem(
    "FIRST_LAST",
    "6 3\n1 3 3 3 7 9\n3 9 4",
    edges=["1 2\n5\n5 6\n", "3 1\n2 2 2\n2\n"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 30000), pick(r, big, 6, 30000)
    top = 9000 if big else 5
    return text([n, q], sorted(ints(r, n, -top, top)), ints(r, q, -top, top))


@problem(
    "CLOSEST_VALUE",
    "4 4\n10 3 7 20\n8 5 100 -4",
    edges=["1 1\n-1000000000\n1000000000\n"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 25000), pick(r, big, 6, 25000)
    top = BILLION if big else 20
    return text([n, q], ints(r, n, -top, top), ints(r, q, -top, top))


@problem("INSERT_POSITION", "4 5\n1 3 5 7\n3 4 0 9 7", edges=["1 3\n0\n-1 0 1"], big=1)
def _(r, big):
    n, q = pick(r, big, 8, 30000), pick(r, big, 6, 30000)
    a = sorted(r.sample(range(-BILLION, BILLION) if big else range(-9, 10), n))
    return text(
        [n, q],
        a,
        [
            r.choice(a) if r.random() < 0.5 else r.choice(a) + r.choice((-1, 1))
            for _ in range(q)
        ],
    )


@problem(
    "SQUARE_ROOT",
    "4\n0\n1\n8\n9",
    edges=[
        "4\n1000000000000000000\n999999999999999999\n999999998000000000\n999999998000000001"
    ],
    big=1,
)
def _(r, big):
    t = pick(r, big, 5, 10**4)
    return text(
        [t],
        *[
            [max(0, r.randint(1, BILLION) ** 2 - r.randint(0, 1))]
            if big
            else [r.randint(0, 200)]
            for _ in range(t)
        ],
    )


@problem(
    "MOUNTAIN_TOP",
    "10 4 3",
    "5 100 0",
    edges=[
        "1 0 0",
        "1000000000 1000000000 1000000000",
        "1000000000 0 0",
        "10 3 4",
        "9 8 8",
    ],
    big=3,
)
def _(r, big):
    return text(ints(r, 3, 1, BILLION if big else 12))


@problem(
    "ROTATED_SEARCH",
    "5 3\n6 9 1 2 4\n9 2 5",
    edges=["1 2\n5\n5 6\n", "3 4\n1 2 3\n1 2 3 4\n"],
    big=1,
)
def _(r, big):
    n, q = pick(r, big, 8, 30000), pick(r, big, 6, 25000)
    a = sorted(r.sample(range(-BILLION, BILLION) if big else range(12), n))
    k = r.randrange(n)
    asked = [r.choice(a) + (r.random() < 0.3) for _ in range(q)]
    return text([n, q], a[k:] + a[:k], asked)


@problem(
    "SORTED_TABLE",
    "3 3 3\n1 4 7\n2 5 8\n3 6 9\n5 0 9",
    edges=["1 1 2\n0\n0 1000000000"],
    big=1,
)
def _(r, big):
    n, m, q = (200, 200, 300) if big else ints(r, 3, 1, 5)
    step = 2 * 10**6 if big else 3
    row, a = [0] * m, []
    for _ in range(n):
        left, new = 0, []
        for x in row:
            left = max(left, x) + r.randint(0, step)
            new.append(left)
        row = new
        a.append(row)
    return text([n, m, q], *a, ints(r, q, 0, row[-1]))


@problem(
    "PRODUCTS_BELOW",
    "3 3 10\n1 2 5\n2 4 9",
    edges=["1 1 1\n1\n1", "1 1 999999999999999999\n1000000000\n1000000000"],
    big=1,
)
def _(r, big):
    n, m = (35000, 40000) if big else ints(r, 2, 1, 7)
    top = BILLION if big else 12
    return text(
        [n, m, r.randint(1, top * top // 2)], ints(r, n, 1, top), ints(r, m, 1, top)
    )


@problem(
    "SAWMILL",
    "4 7\n20 15 10 17",
    "2 4\n2 2",
    edges=["1 1\n1000000000", "1 1000000000\n1000000000"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 60000)
    a = ints(r, n, 1, BILLION if big else 12)
    return text([n, r.randint(1, sum(a))], a)


@problem(
    "TOY_MACHINES",
    "3 7\n3 2 5",
    "1 4\n5",
    edges=["1 1000000000\n1000000000", "2 1\n9 4"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 5, 50000)
    low = r.choice((1, 10**8)) if big else 1
    return text(
        [n, r.randint(1, BILLION if big else 20)],
        ints(r, n, low, BILLION if big else 9),
    )


@problem(
    "PLACE_ROUTERS",
    "5 3\n1 2 8 4 9",
    "2 2\n10 3",
    edges=["3 3\n5 5 5\n", "2 2\n0 500000000\n", "4 2\n0 0 0 9\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000, 2)
    k = r.choice((2, 300, n // 2)) if big else r.randint(2, n)
    return text([n, k], ints(r, n, 0, BILLION if big else 30))


@problem(
    "CUT_ROPES",
    "3 5\n7 4 9",
    "2 10\n3 4",
    edges=["1 1\n1000000000\n", "1 1000000000\n1000000000\n", "2 1\n3 8\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 6, 50000)
    return text(
        [n, r.randint(1, BILLION if big else 20)], ints(r, n, 1, BILLION if big else 20)
    )


@problem(
    "SHARE_BOOKS",
    "5 2\n10 20 30 40 50",
    "3 3\n5 9 1",
    edges=["1 1\n1000000000\n", "4 1\n1 2 3 4\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000)
    return text(
        [n, r.randint(1, 500 if big else n)], ints(r, n, 1, BILLION if big else 15)
    )


@problem(
    "KTH_IN_TABLE",
    "3 3 5",
    "2 4 8",
    edges=[
        "1 1 1\n",
        "100000 100000 10000000000\n",
        "100000 100000 5000000000\n",
        "1 100000 77777\n",
    ],
)
def _(r, big):
    n, m = ints(r, 2, 1, 10**5 if big else 9)
    return text([n, m, r.randint(1, n * m)])


@problem(
    "FLOWER_BOUQUETS",
    "7 2 3\n7 7 7 7 12 7 7",
    "3 2 2\n1 1 1",
    edges=["1 1 1\n1000000000", "50000 50000 50000\n" + "1 " * 49999 + "1"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    k = r.randint(1, 60 if big else 3)
    return text(
        [n, r.randint(1, max(1, n // k)), k], ints(r, n, 1, BILLION if big else 9)
    )


@problem(
    "RAISE_THE_LOWEST",
    "6 2 3\n2 2 2 2 1 1",
    "2 5 1\n5 8",
    edges=["1 100000 1\n1000000000", "1 1 1\n1"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 7, 50000)
    low = r.choice((1, BILLION - 1000)) if big else 1
    return text(
        [n, r.randint(1, 10**5 if big else 4), r.randint(1, n)],
        ints(r, n, low, low + (999 if big else 5)),
    )


@problem(
    "KTH_DIFFERENCE",
    "4 3\n1 6 1 3",
    "2 1\n9 4",
    edges=[
        text([100000, 4999950000], [0] * 100000),
        text([100000, 4999900001], [1, *[0] * 99999]),
        "2 1\n0 1000000000",
        "3 3\n5 5 5",
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 50000, 2)
    return text(
        [n, r.randint(1, n * (n - 1) // 2)], ints(r, n, 0, BILLION if big else 20)
    )


@problem(
    "PAIRS_WITH_SUM",
    "5 6\n1 5 3 3 3",
    "3 100\n1 2 3",
    edges=[
        "1 2\n1\n",
        text([100000, 2], [1] * 100000),
        "4 0\n0 0 0 0\n",
        "2 2000000000\n1000000000 1000000000\n",
    ],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    top = r.choice((1000, 10**6)) if big else 5
    return text([n, r.randint(-top, top)], ints(r, n, -top, top))


@problem(
    "COMMON_CARDS",
    "5 4\n1 2 2 5 9\n2 2 2 9",
    "2 2\n1 3\n2 4",
    edges=["1 1\n1\n1"],
    big=1,
)
def _(r, big):
    n, m = (40000, 45000) if big else ints(r, 2, 1, 8)
    top = 60000 if big else 7
    return text([n, m], sorted(ints(r, n, 1, top)), sorted(ints(r, m, 1, top)))


@problem(
    "HIDDEN_WORD", "programming\n4\ngain\npig\nring\npram", edges=["a\n2\na\naa"], big=1
)
def _(r, big):
    n, q = pick(r, big, 12, 10**4), pick(r, big, 5, 100)
    s, words = word(r, n, "abcd"), []
    for _ in range(q):
        w = "".join(s[i] for i in sorted(r.sample(range(n), r.randint(1, n))))
        words.append(w if r.random() < 0.5 else word(r, max(1, len(w) // 2), "abcd"))
    return text(s, [q], *words)


@problem(
    "CLOSEST_PAIR_SUM",
    "5 10\n1 4 7 12 2",
    "3 5\n1 3 3",
    edges=[
        "3 -1000000000\n1000000000 1000000000 999999999",
        "2 0\n1000000000 1000000000",
        "2 1000000000\n-1000000000 -1000000000",
    ],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 50000, 2)
    top = BILLION if big else 15
    return text([n, r.randint(-top, top)], ints(r, n, -top, top))


@problem(
    "LONGEST_UNIQUE",
    "abcabcbb",
    "zzz",
    edges=["a\n", "abba\n", "aA\n", "dvdf\n", LOWER + LOWER.upper() + "0123456789\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 12, 10**5)
    return word(r, n, LOWER + LOWER.upper() + "0123456789" if big else "abcd") + "\n"


@problem(
    "SHORTEST_RANGE",
    "6 7\n2 3 1 2 4 3",
    "3 100\n1 2 3",
    edges=["1 5\n5\n", "3 6\n1 2 3\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text(
        [n, r.randint(1, 10**13 if big else 40)], ints(r, n, 1, BILLION if big else 9)
    )


@problem(
    "THREE_SUM",
    "5 9\n1 2 3 4 6",
    "3 0\n1 2 3",
    edges=["3 6\n3 1 2\n", "4 0\n-1000000000 1000000000 0 5\n"],
)
def _(r, big):
    n = pick(r, big, 10, 2000, 3)
    a = r.sample(range(-3000, 3000) if big else range(-9, 10), n)
    return text([n, sum(r.sample(a, 3))], a)


@problem(
    "WATER_CONTAINER",
    "6\n1 8 6 2 5 7",
    "2\n4 4",
    edges=["2\n0 5\n", "3\n1 1000000000 1000000000\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000, 2)
    return text([n], ints(r, n, 0, BILLION if big else 12))


@problem("K_DIFFERENT", "7 2\n1 2 1 3 3 1 2", "3 3\n5 6 7", edges=["1 1\n1"], big=2)
def _(r, big):
    n = pick(r, big, 10, 40000)
    top = r.choice((30, 1000, BILLION)) if big else 5
    return text(
        [n, r.randint(1, 25) if big else r.randint(1, min(n, 4))], ints(r, n, 1, top)
    )


@problem(
    "COUNT_CHEAP_RANGES",
    "4 5\n2 1 3 4",
    "2 1\n5 5",
    edges=["1 1\n1", "80000 100000000000000\n" + "1 " * 79999 + "1"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text(
        [n, r.randint(1, 10**13 if big else 25)], ints(r, n, 1, BILLION if big else 9)
    )


@problem(
    "FLIP_ONES",
    "10 2\n1101001110",
    "3 0\n000",
    edges=["1 1\n0", "1 0\n1", "4 4\n0000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 12, 10**5)
    return text(
        [n, r.randint(0, n // r.choice((4, 100)))],
        word(r, n, r.choice(("01", "0111", "0001"))),
    )


@problem(
    "GCD_LCM",
    "3\n12 18\n7 5\n1000000000 999999999",
    edges=["2\n1 1\n1000000000 1000000000\n"],
    big=2,
)
def _(r, big):
    t, rows = pick(r, big, 8, 10**4), []
    for _ in range(t):
        g = r.randint(1, 30000) if big else r.randint(1, 9)
        rows.append([g * x for x in ints(r, 2, 1, BILLION // g if big else 12)])
    return text([t], *rows)


@problem(
    "FACTORIAL_ZEROS",
    "10",
    "25",
    edges=["0\n", "4\n", "5\n", "1000000000000000000\n", "124\n", "125\n"],
)
def _(r, big):
    return text([r.randint(0, 10**18 if big else 700)])


@problem("GOLDBACH", "4\n4\n10\n28\n100", edges=["3\n1000000\n6\n503222"], big=1)
def _(r, big):
    t = pick(r, big, 6, 1000)
    return text([t], *[[2 * r.randint(2, 500000 if big else 60)] for _ in range(t)])


@problem(
    "SMALLEST_MULTIPLE",
    "3\n4 6 10",
    "2\n1000000000 999999999",
    "3\n999999999 999999998 999999997",
    edges=["1\n1", "2\n1000000000 1000000000", "3\n1000000000 387420489 3"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 6, 30000)
    base = [2, 3, 4, 5, 7, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 37, 41, 43]
    if big and r.random() < 0.3:
        base.append(BILLION - 1)
    return text([n], [r.choice(base) * r.choice((1, 2, 3)) for _ in range(n)])


@problem(
    "COMMON_DIVISORS",
    "12 18",
    "7 9",
    edges=[
        "1 1",
        "1000000000000 1000000000000",
        "963761198400 963761198400",
        "999999000001 999999000001",
    ],
    big=2,
)
def _(r, big):
    g = (
        r.choice((10**10, 9699690 * 1000, 999983**2 // 100))
        if big
        else r.choice((1, 2, 6, 12))
    )
    return text([g * r.randint(1, 90), g * r.randint(1, 90)])


@problem(
    "PRIME_FACTORS",
    "360",
    "97",
    edges=[
        "2\n",
        "4\n",
        "1000000000000\n",
        "999999999989\n",
        "999966000289\n",
        "549755813888\n",
        "1999999973\n",
    ],
)
def _(r, big):
    return text([r.randint(2, 10**12 if big else 500)])


@problem("COUNT_PRIMES", "3\n1 10\n8 10\n2 2", edges=["2\n1 1\n1 1000000\n"], big=1)
def _(r, big):
    q = pick(r, big, 8, 50000)
    return text([q], *(span(r, 10**6 if big else 60) for _ in range(q)))


@problem(
    "PRIMES_IN_RANGE",
    "10 30",
    "1 2",
    edges=[
        "1 1\n",
        "4 4\n",
        "999999000000 1000000000000\n",
        "1 1000001\n",
        "999966000289 999966000289\n",
    ],
)
def _(r, big):
    a = r.randint(1, 10**12 - 10**6 if big else 300)
    return text([a, a + r.randint(0, 10**6 if big else 60)])


@problem("DIVISOR_SUMS", "3\n6 7 12", edges=["2\n1 1000000\n"], big=1)
def _(r, big):
    q = pick(r, big, 6, 50000)
    return text([q], ints(r, q, 1, 10**6 if big else 100))


@problem(
    "TOTIENT",
    "4\n1\n10\n7\n36",
    edges=["2\n1024\n30030", "4\n999999937\n1000000000\n999950884\n1"],
    big=1,
)
def _(r, big):
    t = pick(r, big, 6, 100)
    return text([t], *[[r.randint(1, BILLION if big else 400)] for _ in range(t)])


@problem(
    "PRIME_IN_FACTORIAL",
    "10 2",
    "6 9",
    "5 7",
    edges=[
        "1 2",
        "100 64",
        "3000 1000",
        "1000000000000000000 2",
        "1000000000000000000 999999999989",
        "999999999999999999 1000000000000",
        "1000000 999966000289",
    ],
    big=4,
)
def _(r, big):
    if big:
        m = r.choice((2**39, 6**15, 9699690 * 30030, 999983 * 7, r.randint(2, 10**12)))
    else:
        m = r.randint(2, 60)
    return text([r.randint(1, 10**18 if big else 100), m])


@problem(
    "LAST_DIGIT", "7\n3", "12\n100", edges=["5\n0\n", "10\n1\n", "3\n4\n", "2\n12\n"]
)
def _(r, big):
    n = 10**5 if big else 3
    return "".join(
        str(r.randint(1, 9)) + word(r, r.randint(0, n - 1), "0123456789") + "\n"
        for _ in range(2)
    )


@problem(
    "MOD_POW",
    "4\n2 10 1000\n3 0 7\n5 3 1\n0 0 5",
    edges=["3\n1000000000 1000000000000000000 999999937\n0 5 9\n7 0 1\n"],
    big=2,
)
def _(r, big):
    t = pick(r, big, 8, 5000)
    a, b = (BILLION, 10**18) if big else (12, 12)
    return text(
        [t], *([r.randint(0, a), r.randint(0, b), r.randint(1, a)] for _ in range(t))
    )


@problem(
    "POWER_SUM",
    "3\n2 4 100\n3 3 5\n1 10 7",
    edges=[
        "4\n0 1 1\n0 5 10\n1000000000 1000000000000000000 1000000000\n2 1000000000000000000 999999937\n"
    ],
)
def _(r, big):
    t = pick(r, big, 5, 1000)
    top, count = (BILLION, 10**18) if big else (9, 12)
    return text(
        [t],
        *[
            [r.randint(0, top), r.randint(1, count), r.randint(1, top)]
            for _ in range(t)
        ],
    )


@problem(
    "MOD_INVERSE",
    "3 7\n1 3\n6 2\n5 5",
    edges=["2 2\n0 1\n1 1", "2 1000000007\n1 1000000006\n0 5"],
    big=2,
)
def _(r, big):
    t = pick(r, big, 6, 10**4)
    p = r.choice(
        (1000000007, 998244353, 999999937) if big else (2, 3, 5, 7, 11, 13, 101)
    )
    return text([t, p], *[[r.randrange(p), r.randint(1, p - 1)] for _ in range(t)])


@problem(
    "HUGE_EXPONENT",
    "2 1000\n123",
    "7 13\n1000000000000000000000",
    edges=["0 5\n1", "5 1\n99", "1000000000 999999999\n1" + "0" * 300],
    big=2,
)
def _(r, big):
    return text(
        [r.randint(0, BILLION if big else 30), r.randint(1, BILLION if big else 50)],
        str(r.randint(1, 9))
        + word(r, 99999 if big else r.randint(0, 25), "0123456789"),
    )


@problem(
    "BIG_MULTIPLY",
    "3\n7 8 10\n0 5 3\n1000000000000000000 1000000000000000000 999999999999999989",
    edges=["2\n5 5 1\n1000000000000000000 999999999999999999 1000000000000000000"],
    big=1,
)
def _(r, big):
    t = pick(r, big, 6, 10**4)
    top = 10**18 if big else 30
    return text(
        [t],
        *[
            [*ints(r, 2, 0, top), r.randint(top // 2 + 1 if big else 1, top)]
            for _ in range(t)
        ],
    )


@problem(
    "REPEATED_DIGIT",
    "7 3 10",
    "1 6 7",
    edges=["9 1000000000000000000 1000000000", "9 1 9", "1 999999999999999999 1"],
    big=3,
)
def _(r, big):
    return text(
        [
            r.randint(1, 9),
            r.randint(1, 10**18 if big else 40),
            r.randint(1, BILLION if big else 60),
        ]
    )


@problem(
    "POWER_TOWER",
    "4\n3 7 1\n2 3 2\n0 0 5\n0 0 0",
    edges=[
        "6\n0 1 0\n5 0 0\n5 0 9\n1 1000000000 100\n500000003 2 3\n1000000000 1000000000 40"
    ],
    big=1,
)
def _(r, big):
    t = pick(r, big, 6, 10**4)
    return text([t], *[ints(r, 3, 0, BILLION if big else 12) for _ in range(t)])


@problem(
    "FOUR_LISTS",
    "2\n1 2\n-2 -1\n-1 2\n0 2",
    "1\n1\n2\n3\n4",
    edges=["1\n0\n0\n0\n0\n", text([500], *[[0] * 500] * 4)],
    big=2,
)
def _(r, big):
    n = pick(r, big, 6, 1000)
    top = r.choice((10**8, 3000)) if big else 4
    return text([n], *[ints(r, n, -top, top) for _ in range(4)])


@problem(
    "CLOSEST_SUBSET",
    "4 10\n3 8 5 9",
    "2 100\n1 2",
    edges=["1 0\n5", "1 1000000000000\n1", "36 180\n" + "10 " * 35 + "10"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 9, 36)
    a = ints(r, n, 1, 10**10 if big else 30)
    return text([n, r.randint(0, sum(a))], a)


@problem(
    "XOR_SUBSETS",
    "4 6\n1 2 4 6",
    "2 5\n1 2",
    edges=["1 0\n0", "36 0\n" + "0 " * 35 + "0", "36 1\n" + "1 " * 35 + "1"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 9, 36)
    a = [
        y ^ (BILLION if y % 3 else 0)
        for y in ints(r, n, 0, 10**17 if big and r.random() < 0.5 else 20)
    ]
    x = 0
    for y in r.sample(a, r.randint(0, n)):
        x ^= y
    return text([n, x + (r.random() < 0.2)], a)


@problem(
    "BEST_REMAINDER",
    "4 4\n5 2 4 1",
    "3 20\n199 41 299",
    edges=["1 1\n5", "1 7\n7", "36 1000000000\n" + "1000000000 " * 35 + "1"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 8, 36)
    m = r.randint(BILLION // 2, BILLION) if big else r.randint(1, 60)
    step = r.choice((1, 10**7)) if big else 1
    return text(
        [n, m], [x * step for x in ints(r, n, 1, BILLION // step if big else 50)]
    )


@problem(
    "SUBSET_SUM_40",
    "4 5\n1 4 5 2",
    "2 0\n3 4",
    edges=[text([36, 18], [1] * 36), "1 1\n1\n", text([36, 0], [1] * 36)],
    big=3,
)
def _(r, big):
    n = pick(r, big, 12, 36)
    a = ints(r, n, 1, r.choice((50, BILLION)) if big else 10)
    return text([n, sum(x for x in a if r.random() < 0.5)], a)


@problem(
    "FAIR_SPLIT",
    "4\n8 6 7 5",
    "3\n1 2 9",
    edges=["1\n5\n", text([36], [10**12] * 35 + [1])],
)
def _(r, big):
    n = pick(r, big, 9, 36)
    return text([n], ints(r, n, 1, 10**12 if big else 40))


@problem("SIX_NUMBERS", "2\n2 3", "1\n1", "2\n-1 1", edges=["1\n0", "1\n-30000"], big=2)
def _(r, big):
    n = pick(r, big, 5, 60)
    top = r.choice((30, 30000)) if big else 6
    return text([n], r.sample(range(-top, top + 1), n))


@problem(
    "HEAVY_BACKPACK",
    "3 5\n2 3\n3 4\n4 6",
    "1 0\n1 9",
    edges=[
        "1 1000000000000000\n1 1",
        "2 199999999999999\n100000000000000 5\n100000000000000 6",
    ],
    big=3,
)
def _(r, big):
    n = pick(r, big, 8, 34)
    top = 10**14 if big else 15
    items = [ints(r, 2, 1, top) for _ in range(n)]
    return text([n, min(10**15, r.randint(0, sum(a for a, _ in items)))], *items)


@problem(
    "BALANCED_BRACKETS",
    "([]{})",
    "([)]",
    "((",
    edges=["]\n", "(\n", "()\n", "(" * 50000 + ")" * 50000 + "\n", ")(\n"],
    big=2,
)
def _(r, big):
    s = brackets(r, pick(r, big, 6, 50000))
    if r.random() < 0.5:
        i, j = sorted(ints(r, 2, 0, len(s) - 1))
        s = s[:i] + s[j] + s[i + 1 : j] + s[i] + s[j + 1 :] if i < j else s
    return s + "\n"


@problem(
    "WORD_FREQUENCY",
    "6\nred\nblue\nred\ngreen\nblue\nred",
    "2\nb\na",
    edges=["1\nz\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 12, 50000)
    words = [word(r, r.randint(1, 10 if big else 2)) for _ in range(max(1, n // 4))]
    return text([n], *r.choices(words, k=n))


@problem("POSTFIX", "3 4 + 2 *", "10 2 3 - -", edges=["-7\n", "0 5 -\n"], big=1)
def _(r, big):
    left, out, stack = pick(r, big, 8, 40000), [], []
    while left or len(stack) > 1:
        if left and (len(stack) < 2 or r.random() < 0.5):
            x = r.randint(-1000, 1000) if big else r.randint(-9, 9)
            out.append(x)
            stack.append(x)
            left -= 1
        else:
            b, a = stack.pop(), stack.pop()
            ops = {"+": a + b, "-": a - b, "*": a * b}
            op = r.choice("+-*")
            if abs(ops[op]) > 10**15:
                op = "+" if a * b < 0 else "-"
            out.append(op)
            stack.append(ops[op])
    return text(out)


@problem(
    "JOIN_ROPES",
    "4\n4 3 2 6",
    "1\n8",
    edges=["2\n1000000000 1000000000\n", "6\n1 1 1 1 1 1\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 6, 50000)
    return text([n], ints(r, n, 1, BILLION if big else 12))


@problem(
    "PRINT_QUEUE",
    "4 3\n1 2 3 4",
    "6 1\n1 1 9 1 1 1",
    edges=["1 1\n5\n", "3 3\n2 2 2\n"],
)
def _(r, big):
    n = pick(r, big, 10, 1000)
    return text([n, r.randint(1, n)], ints(r, n, 1, 9 if big else 4))


@problem("TICKET_QUEUE", "3\n2 3 2", "4\n5 1 1 1", edges=["1\n1", "1\n100"], big=1)
def _(r, big):
    n = pick(r, big, 8, 1000)
    return text([n], ints(r, n, 1, 100 if big else 5))


@problem(
    "BROWSER_HISTORY",
    "7\nvisit news\nvisit maps\nback\nback\nback\nforward\nvisit mail",
    edges=["2\nforward\nback"],
    big=1,
)
def _(r, big):
    q = pick(r, big, 10, 30000)
    return text(
        [q],
        *[
            "visit " + word(r, r.randint(1, 5), "abc")
            if r.random() < 0.4
            else r.choice(("back", "back", "forward"))
            for _ in range(q)
        ],
    )


@problem("KTH_LARGEST_LIVE", "6 3\n5 1 9 4 9 7", "2 2\n3 3", edges=["1 1\n0"], big=1)
def _(r, big):
    n = pick(r, big, 9, 30000)
    return text(
        [n, r.randint(1, n // (9 if big else 1))], ints(r, n, 0, BILLION if big else 12)
    )


@problem(
    "NEXT_GREATER",
    "5\n2 1 2 4 3",
    "3\n5 5 5",
    edges=["1\n1\n", text([100000], range(100000, 0, -1))],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    return text([n], ints(r, n, 1, 10**6 if big else 6))


@problem(
    "PRICE_SPAN",
    "7\n100 80 60 70 60 75 85",
    "3\n5 5 5",
    edges=["1\n1", text([50000], range(1, 50001))],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text([n], ints(r, n, 1, BILLION if big else 8))


@problem(
    "CONCERT_TICKETS",
    "5 3\n5 3 7 8 5\n4 8 3",
    edges=["1 2\n5\n5 5", "1 1\n5\n4"],
    big=1,
)
def _(r, big):
    n, m = (30000, 35000) if big else ints(r, 2, 1, 7)
    top = BILLION if big else 10
    return text([n, m], ints(r, n, 1, top), ints(r, m, 1, top))


@problem(
    "REMOVE_DIGITS",
    "1432219 3",
    "10200 1",
    "10 2",
    edges=["9 0", "9 1", "12345 2", "0 0"],
    big=1,
)
def _(r, big):
    n = 99999 if big else r.randint(0, 9)
    return text(
        [
            str(r.randint(1, 9)) + word(r, n, "0123456789" if big else "0123"),
            r.randint(0, n + 1),
        ]
    )


@problem(
    "RUNNING_MEDIAN",
    "5\n5 2 8 1 9",
    "2\n-1 -2",
    edges=["1\n0\n", text([50000], range(50000, 0, -1))],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    top = 10**6 if big else 9
    return text([n], ints(r, n, -top, top))


@problem(
    "HISTOGRAM",
    "6\n2 1 5 6 2 3",
    "3\n4 4 4",
    edges=["1\n0\n", text([50000], list(range(1, 50001))), "4\n4 3 2 1\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text([n], ints(r, n, BILLION // 2 if big else 0, BILLION if big else 8))
