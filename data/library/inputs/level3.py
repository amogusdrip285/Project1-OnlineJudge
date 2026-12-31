"""Test inputs of the problems of level 3."""

from .common import (
    BILLION,
    LOWER,
    SNAKE,
    boss_edges,
    grid,
    ints,
    maze,
    pair,
    pick,
    problem,
    put,
    text,
    tree,
    tree_edges,
    weighted,
    word,
)


@problem(
    "COUNT_ISLANDS",
    "4 5\n##..#\n#...#\n..#..\n.#..#",
    "1 3\n...",
    edges=[
        "1 1\n#\n",
        text([500, 500], *["#" * 500] * 500),
        text(
            [500, 500],
            *(["#" * 500, "#" + "." * 499, "#" * 500, "." * 499 + "#"] * 125),
        ),
    ],
)
def _(r, big):
    n, m = (500, 500) if big else ints(r, 2, 1, 7)
    return text([n, m], *grid(r, n, m, "#.", [1, 1]))


@problem(
    "KNIGHT_MOVES",
    "8\n1 1\n8 8",
    "3\n1 1\n2 2",
    edges=["1\n1 1\n1 1\n", "2\n1 1\n1 2\n", "1000\n1 1\n1000 1000\n"],
)
def _(r, big):
    n = pick(r, big, 8, 1000)
    return text([n], ints(r, 2, 1, n), ints(r, 2, 1, n))


@problem(
    "LARGEST_ISLAND",
    "4 5\n##..#\n#...#\n..#..\n.###.",
    "1 2\n..",
    edges=["1 1\n#\n", text([1000, 1000], *["#" * 1000] * 1000)],
)
def _(r, big):
    n, m = (1000, 700) if big else ints(r, 2, 1, 7)
    return text([n, m], *grid(r, n, m, "#.", [6, 4]))


@problem(
    "ISLAND_COAST",
    "4 5\n##...\n##.#.\n...##\n#....",
    "3 3\n###\n#.#\n###",
    edges=["1 1\n.", "1 1\n#"],
    big=2,
)
def _(r, big):
    n, m = (400, 400) if big else ints(r, 2, 1, 7)
    return text([n, m], *grid(r, n, m, "#.", [r.choice((1, 2)), 1]))


@problem(
    "ROOMS_AND_DOORS",
    "6 4\n1 2\n2 3\n3 1\n5 6",
    "3 0",
    edges=[
        "1 0",
        "1 1\n1 1",
        text([50000, 49999], *[[i, i + 1] for i in range(1, 50000)]),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 9, 50000), pick(r, big, 8, 40000, 0)
    return text([n, m], *[ints(r, 2, 1, n) for _ in range(m)])


@problem(
    "DOUBLE_OR_MINUS",
    "4 6",
    "10 1",
    edges=["1 1", "1 10000", "10000 1", "9999 10000", "2 9999"],
)
def _(r, big):
    return text(ints(r, 2, 1, 10**4 if big else 40))


@problem(
    "MAZE_SHORTEST_PATH",
    "3 4\nS.#.\n..#E\n#...",
    "2 2\nS#\n#E",
    edges=[
        "1 2\nES\n",
        text(
            [500, 500],
            put(SNAKE[0], 0, "S"),
            *SNAKE[1:-2],
            put(SNAKE[-2], 0, "E"),
            SNAKE[-1],
        ),
    ],
    big=2,
)
def _(r, big):
    return (
        maze(r, 500, 500, 25) if big else maze(r, r.randint(1, 6), r.randint(2, 6), 30)
    )


@problem(
    "BIPARTITE_CHECK",
    "4 3\n1 2\n2 3\n3 4",
    "5 4\n1 2\n3 4\n4 5\n5 3",
    edges=[
        "1 0\n",
        text([49999, 49999], *([i, i % 49999 + 1] for i in range(1, 50000))),
    ],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 7, 50000, 2), pick(r, big, 7, 50000, 0)
    side = [r.random() < 0.5 for _ in range(n + 1)]
    rows = []
    for _ in range(m):
        a, b = pair(r, n)
        if side[a] != side[b] or (not big and r.random() < 0.1):
            rows.append([a, b])
    return text([n, len(rows)], *rows)


@problem(
    "WATER_JUGS",
    "3 5 4",
    "2 4 3",
    edges=["1 1 0\n", "1000 999 500\n", "7 7 7\n", "5 9 1000\n"],
)
def _(r, big):
    return text(ints(r, 3, 1, 1000) if big else ints(r, 3, 1, 12))


@problem(
    "FIND_CYCLE",
    "4 4\n1 2\n2 3\n3 1\n3 4",
    "4 2\n1 2\n3 4",
    edges=["1 0\n", "3 2\n1 2\n2 3\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 30000)
    edges = [e for e in tree_edges(r, n) if r.random() < 0.9]
    if n > 1 and r.random() < 0.5:
        e = pair(r, n)
        if e not in edges and e[::-1] not in edges:
            edges.append(e)
    return text([n, len(edges)], *edges)


@problem(
    "SNAKES_AND_LADDERS",
    "20 3\n3 15\n17 4\n9 2",
    "10 0",
    "14 6\n2 1\n3 8\n4 9\n5 10\n6 11\n7 12",
    edges=["2 0", "100000 0"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 30, 10**5, 3)
    k = r.randint(0, (n - 1) // 2 // (3 if big else 1))
    rest = r.sample(range(2, n), 2 * ((min(2 * k, n - 2)) // 2))
    return text(
        [n, len(rest) // 2],
        *[[a, b] for a, b in zip(rest[::2], rest[1::2], strict=True)],
    )


@problem(
    "NUMBER_LOCK",
    "0000 0202\n4\n0201 0101 0102 1212",
    "0000 8888\n0\n",
    "0000 5555\n8\n0001 0010 0100 1000 0009 0090 0900 9000",
    edges=["1234 1234\n0\n"],
    big=3,
)
def _(r, big):
    combos = [f"{x:04}" for x in r.sample(range(10000), 10000)]
    k = r.randint(2000, 5500) if big else r.randint(0, 3000)
    return text(combos[:2], [k], combos[2 : k + 2])


@problem(
    "SUBTREE_SIZES",
    "5\n1 1 2 2",
    "4\n3 1 3",
    edges=["1\n\n", text([50000], [*range(3, 50001), 1])],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text([n], tree(r, n, "random" if big else None)[2:])


@problem("FAMILY_LEVELS", "6\n1 1 2 2 3", "3\n3 1", edges=["1\n", "2\n1\n"], big=2)
def _(r, big):
    n = pick(r, big, 10, 30000, 2)
    return text([n], tree(r, n)[2:])


@problem(
    "LEAF_PATHS",
    "5\n1 2 4\n1 3 2\n3 4 5\n3 5 1",
    "3\n1 2 7\n1 3 7",
    edges=["2\n2 1 1000000000\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 25000, 2)
    return text(
        [n], *[[*e, r.randint(1, BILLION if big else 5)] for e in tree_edges(r, n)]
    )


@problem(
    "TREE_LEAVES",
    "6\n1 1 2 2 5",
    "1\n",
    edges=["2\n1", text([50000], [*range(3, 50001), 1])],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text([n], tree(r, n)[2:])


@problem("TREE_DIAMETER", "5\n1 2\n1 3\n3 4\n3 5", "1", edges=["2\n1 2\n"], big=1)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text(
        [n], *tree_edges(r, n, r.choice(("deep", "random", "chain")) if big else None)
    )


@problem(
    "REBUILD_TREE",
    "5\n1 2 4 5 3\n4 2 5 1 3",
    "2\n1 2\n1 2",
    edges=["1\n1\n1\n", text([2000], list(range(1, 2001)), list(range(1, 2001)))],
)
def _(r, big):
    n = pick(r, big, 8, 2000)
    inside = r.sample(range(1, n + 1), n)
    pre, todo = [], [(0, n)]
    while todo:
        a, b = todo.pop()
        if a < b:
            k = r.randrange(a, b)
            pre.append(inside[k])
            todo += [(k + 1, b), (a, k)]
    return text([n], pre, inside)


@problem(
    "TREE_ORDERS",
    "5\n2 3\n4 5\n0 0\n0 0\n0 0",
    "3\n0 2\n3 0\n0 0",
    edges=["1\n0 0", text([5000], *[[i + 1, 0] for i in range(1, 5000)], [0, 0])],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 5000)
    label = [1, *r.sample(range(2, n + 1), n - 1)]
    child = {x: [0, 0] for x in label}
    free = [(1, 0), (1, 1)]
    for x in label[1:]:
        i = r.randrange(max(0, len(free) - 6) if big else 0, len(free))
        free[i], free[-1] = free[-1], free[i]
        p, side = free.pop()
        child[p][side] = x
        free += [(x, 0), (x, 1)]
    return text([n], *[child[x] for x in range(1, n + 1)])


@problem(
    "TREE_CENTER",
    "5\n1 2\n2 3\n3 4\n3 5",
    "4\n1 2\n2 3\n3 4",
    edges=["1", "2\n1 2", "3\n2 1\n2 3"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text([n], *tree_edges(r, n))


@problem(
    "BST_INSERT",
    "6\n5 2 8 1 3 9",
    "3\n1 2 3",
    edges=["1\n7", text([50000], range(50000, 0, -1))],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 40000)
    return text([n], r.sample(range(1, BILLION if big else 20), n))


@problem(
    "SAME_SHAPE", "2\n4\n1 1 2\n1 1 3\n4\n1 2 3\n1 1 1", edges=["1\n2\n1\n1"], big=2
)
def _(r, big):
    rows, t = [], r.choice((1, 40)) if big else r.randint(1, 4)
    for _ in range(t):
        n = 40000 // t if big else r.randint(2, 8)
        a = tree(r, n, r.choice(("random", "deep", "wide")))
        label = [0, 1, *r.sample(range(2, n + 1), n - 1)]
        b = [0] * (n + 1)
        for i in range(2, n + 1):
            b[label[i]] = label[a[i]]
        if r.random() < 0.5:
            x = label[-1]
            b[x] = 1 if b[x] != 1 or b.count(x) else b[x]
        rows += [[n], a[2:], b[2:]]
    return text([t], *rows)


@problem("CLIMBING_STAIRS", "3", "5", edges=["1\n", "2\n", "1000000\n", "44\n", "45\n"])
def _(r, big):
    return text([r.randint(1, 10**6 if big else 60)])


@problem(
    "TREASURE_ROW", "5\n2 7 9 3 1", "4\n5 1 1 5", edges=["1\n0\n", "2\n3 8\n"], big=1
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text([n], ints(r, n, 0, BILLION if big else 20))


@problem(
    "NUMBER_TRIANGLE",
    "4\n7\n3 8\n8 1 0\n2 7 4 4",
    "1\n-5",
    edges=["2\n1\n-2 -3\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 6, 400)
    top = 10**6 if big else 9
    return text([n], *[ints(r, i, -top, top) for i in range(1, n + 1)])


@problem(
    "SECRET_NUMBERS", "12", "2263", "100", edges=["0", "10", "27", "1" * 22, "301"]
)
def _(r, big):
    n = 10**5 if big else r.randint(1, 12)
    return text(
        "1"
        + word(r, n - 1, "1212123456789" if big else "0123").replace("9", "10")[: n - 1]
    )


@problem(
    "FROG_JUMPS",
    "5 3\n10 30 40 50 20",
    "3 1\n10 20 10",
    edges=["1 5\n9", "2 100\n1 1000000000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 11, 50000)
    return text(
        [n, r.choice((2, 100)) if big else r.randint(1, 4)],
        ints(r, n, 1, BILLION if big else 20),
    )


@problem(
    "HOLIDAY_PLAN",
    "3\n10 40 70\n20 50 80\n30 60 90",
    "1\n5 9 1",
    edges=["2\n9 0 0\n9 0 0"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 7, 40000)
    return text([n], *[ints(r, 3, 0, 10**4 if big else 12) for _ in range(n)])


@problem(
    "CUT_THE_ROD",
    "8\n1 5 8 9 10 17 17 20",
    "3\n5 6 7",
    edges=["1\n0", "2000\n1000000000 " + "0 " * 1998 + "0"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 11, 2000)
    step = BILLION // n if big else 5
    return text([n], [r.randint(0, i * step) for i in range(1, n + 1)])


@problem("DICE_SUMS", "3", "7", edges=["1", "6", "1000000"])
def _(r, big):
    return text([r.randint(1, 10**6 if big else 40)])


@problem(
    "GRID_PATHS",
    "3 3\n...\n.*.\n...",
    "1 2\n.*",
    edges=[
        "1 1\n.\n",
        "1 1\n*\n",
        text([500, 500], *["." * 500] * 500),
        "2 2\n*.\n..\n",
    ],
)
def _(r, big):
    n, m = (500, 500) if big else ints(r, 2, 1, 7)
    rows = grid(r, n, m, ".*", [95, 5] if big else [80, 20])
    if big:
        rows[0], rows[-1] = put(rows[0], 0, "."), put(rows[-1], m - 1, ".")
    return text([n, m], *rows)


@problem(
    "COIN_CHANGE",
    "3 6\n1 3 4",
    "2 3\n2 4",
    edges=["1 50000\n1\n", "1 1\n2\n", "2 49999\n2 50000\n"],
    big=3,
)
def _(r, big):
    n, s = pick(r, big, 4, 20), r.randint(40000, 50000) if big else r.randint(1, 40)
    return text([n, s], r.sample(range(2, r.choice((60, 5000)) if big else 15), n))


@problem(
    "KNAPSACK",
    "3 50\n10 60\n20 100\n30 120",
    "1 5\n6 100",
    edges=["1 1\n1 1000000000\n"],
    big=3,
)
def _(r, big):
    n, w = pick(r, big, 7, 100), 10**4 if big else r.randint(1, 20)
    top = BILLION if big else 20
    heaviest = r.choice((300, 10000)) if big else 12
    return text(
        [n, w], *([r.randint(1, heaviest), r.randint(1, top)] for _ in range(n))
    )


@problem(
    "COIN_WAYS",
    "3 5\n1 2 5",
    "1 3\n2",
    edges=["1 1\n1\n", text([100, 100000], list(range(1, 101))), "2 7\n10 7\n"],
)
def _(r, big):
    n = pick(r, big, 4, 100)
    return text(
        [n, r.randint(90000, 10**5) if big else r.randint(1, 25)],
        r.sample(range(1, 900 if big else 10), n),
    )


@problem(
    "LARGEST_SQUARE",
    "4 5\n.....\n.*...\n.....\n..*..",
    "1 1\n*",
    edges=["1 3\n.*.\n", text([600, 900], *["." * 900] * 600)],
)
def _(r, big):
    n, m = (1000, 800) if big else ints(r, 2, 1, 8)
    return text([n, m], *grid(r, n, m, ".*", [60 if big else 7, 1]))


@problem(
    "TWO_EQUAL_BAGS",
    "4\n1 5 11 5",
    "3\n2 2 9",
    edges=["1\n500", "200\n" + "500 " * 199 + "499"],
    big=3,
)
def _(r, big):
    n = pick(r, big, 9, r.choice((8, 60, 200)))
    return text([n], ints(r, n, 1, 500 if big else 20))


@problem(
    "LONGEST_ZIGZAG",
    "6\n1 7 4 9 2 5",
    "4\n1 2 3 4",
    edges=["1\n5", "3\n2 2 2", "4\n4 4 1 1"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 12, 50000)
    return text([n], ints(r, n, 1, BILLION if big else 6))


@problem(
    "LIS",
    "8\n10 9 2 5 3 7 101 18",
    "4\n7 7 7 7",
    edges=["1\n5\n", text([100000], range(1, 100001))],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    return text([n], ints(r, n, 1, 10**6 if big else 9))


@problem(
    "LCS", "abcbdab\nbdcaba", "abc\nxyz", edges=["a\na\n", text("a" * 3000, "a" * 2999)]
)
def _(r, big):
    letters = r.choice(("ab", "abcd", LOWER)) if big else "abc"
    return text(*(word(r, pick(r, big, 9, 3000), letters) for _ in range(2)))


@problem(
    "EDIT_DISTANCE",
    "kitten\nsitting",
    "abc\nabc",
    edges=["a\nb\n", text("a" * 1000, "b"), text("a", "a" * 1000)],
)
def _(r, big):
    s = word(r, pick(r, big, 7, 900), "abc" if not big else LOWER)
    t = "".join(
        r.choice((c, c, c, "", word(r, 1), c + word(r, 1))) if r.random() < 0.4 else c
        for c in s
    )
    return text(s, (t or "a")[:1000])


@problem(
    "PALINDROME_SUBSEQUENCE",
    "character",
    "abc",
    edges=["a\n", "ab\n", "a" * 2000 + "\n"],
)
def _(r, big):
    return word(r, pick(r, big, 10, 2000), LOWER[: 8 if big else 3]) + "\n"


@problem(
    "SPLIT_WORDS",
    "catsand\n4\ncat\ncats\nand\nsand",
    "abc\n2\nab\nbc",
    edges=["a\n1\na\n", "a" * 5000 + "\n3\na\naa\naaa\n"],
)
def _(r, big):
    letters = "ab"
    words = sorted(
        {
            word(r, r.randint(1, 20 if big else 3), letters)
            for _ in range(190 if big else 5)
        }
        | ({"a", "b"} if big else set())
    )
    s = "".join(r.choice(words) for _ in range(5000))[
        : 5000 if big else r.randint(1, 12)
    ]
    return text(s, [len(words)], *words)


@problem(
    "BEST_INCREASING_SUM",
    "6\n1 101 2 3 100 4",
    "3\n3 2 1",
    edges=["1\n5\n", "3\n4 4 4\n"],
)
def _(r, big):
    n = pick(r, big, 10, 3000)
    return text([n], ints(r, n, 1, BILLION if big else 15))


@problem(
    "COUNT_HIDDEN",
    "rabbbit\nrabbit",
    "abc\nabd",
    edges=["a\naa", "a" * 5000 + "\n" + "a" * 1000],
    big=2,
)
def _(r, big):
    s = word(r, 5000 if big else r.randint(1, 12), "abcde"[: r.randint(2, 5)])
    return text(s, word(r, r.randint(20, 1000) if big else r.randint(1, 5), "ab"))


@problem(
    "INTERLEAVED",
    "3\nabc xyz axbycz\naab aac aaacab\nab cd dcab",
    edges=["2\na b abc\na a aa"],
    big=2,
)
def _(r, big):
    rows = []
    for _ in range(10 if big else r.randint(1, 5)):
        n, m = (r.randint(900, 1000), r.randint(900, 1000)) if big else ints(r, 2, 1, 5)
        letters = r.choice(("ab", "aaaaab"))
        a, b = word(r, n, letters), word(r, m, letters)
        x, y = iter(a), iter(b)
        c = [
            next(x) if which else next(y)
            for which in r.sample([1] * n + [0] * m, n + m)
        ]
        if r.random() < 0.6:
            i, j = ints(r, 2, 0, n + m - 1)
            c[i], c[j] = c[j], c[i]
        rows.append([a, b, "".join(c)])
    return text([len(rows)], *rows)


@problem(
    "COMMON_SUBSTRING",
    "bananas\ncabana",
    "abc\nxyz",
    "abxcd\ncdyab",
    edges=["a\na", "a" * 3000 + "\n" + "a" * 2999],
    big=2,
)
def _(r, big):
    n, m = (3000, 3000) if big else ints(r, 2, 1, 10)
    letters = r.choice(("ab", "abcd"))
    return text(word(r, n, letters), word(r, m, letters))


@problem(
    "PAID_JOBS",
    "4\n2 4 4\n3 6 6\n6 8 2\n5 7 3",
    "2\n1 5 9\n5 6 1",
    edges=["1\n1 1000000000 1000000000", "2\n1 2 5\n3 4 5"],
    big=1,
)
def _(r, big):
    n, top = pick(r, big, 9, 20000), BILLION if big else 15
    rows = []
    for a in ints(r, n, 1, top):
        rows.append(
            [a, min(top, a + r.randint(0, 10**6 if big else 6)), r.randint(1, top)]
        )
    return text([n], *rows)


@problem("MATRIX_CHAIN", "3\n10 30 5 60", "1\n4 7", edges=["2\n1 2 3\n"])
def _(r, big):
    n = pick(r, big, 6, 200)
    return text([n], ints(r, n + 1, 1, 1000 if big else 12))


@problem(
    "POP_THE_BALLOONS",
    "4\n3 1 5 8",
    "2\n1 5",
    edges=["1\n0", "200\n" + "1000 " * 199 + "1000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 8, 200)
    return text([n], ints(r, n, 0, 1000 if big else 9))


@problem(
    "COMPANY_PARTY",
    "5\n10 3 4 5 6\n1 2\n1 3\n2 4\n2 5",
    "1\n7",
    edges=["2\n1 9\n1 2\n", "4\n9 1 1 9\n1 2\n2 3\n3 4\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    top = 10**6 if big else 9
    return text(
        [n],
        ints(r, n, 1, top),
        *boss_edges(r, n, r.choice(("deep", "random")) if big else None),
    )


@problem(
    "TREE_PAIRS",
    "5\n1 2\n1 3\n3 4\n3 5",
    edges=["1\n", "2\n2 1\n", "4\n1 2\n1 3\n1 4\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 10, 30000)
    return text([n], *tree_edges(r, n))


@problem(
    "BEST_TREE_PATH",
    "5\n4 -2 3 10 -7\n1 2\n1 3\n2 4\n3 5",
    "2\n-5 -3\n1 2",
    edges=["1\n-1000000000\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 25000)
    top = BILLION if big else 9
    return text([n], ints(r, n, -top, top), *tree_edges(r, n))


@problem(
    "TREE_MATCHING",
    "5\n1 2\n1 3\n3 4\n3 5",
    "4\n1 2\n2 3\n3 4",
    edges=["1", "2\n1 2"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 11, 50000)
    return text(
        [n], *tree_edges(r, n, r.choice(("deep", "random", "chain")) if big else None)
    )


@problem(
    "TREE_COLORINGS", "3\n1 2\n2 3", "4\n1 2\n1 3\n1 4", edges=["1", "2\n1 2"], big=2
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text([n], *tree_edges(r, n))


@problem(
    "EVEN_FOREST",
    "6\n1 2\n1 3\n3 4\n3 5\n5 6",
    "2\n1 2",
    edges=["4\n1 2\n1 3\n1 4", "4\n1 2\n2 3\n3 4"],
    big=2,
)
def _(r, big):
    n = 50000 if big else 2 * r.randint(1, 5)
    return text(
        [n], *tree_edges(r, n, r.choice(("deep", "random", "chain")) if big else None)
    )


@problem(
    "BEST_CONNECTED_PART",
    "5\n3 -5 4 2 -1\n1 2\n2 3\n1 4\n4 5",
    "2\n-4 -3\n1 2",
    edges=["1\n-1000000000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 40000)
    top = BILLION if big else 9
    return text([n], ints(r, n, -top, top), *tree_edges(r, n))


@problem(
    "GUARD_POSTS",
    "6\n1 2\n1 3\n2 4\n2 5\n3 6",
    edges=["1\n", "2\n1 2\n", "7\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 30000)
    return text([n], *tree_edges(r, n, r.choice(("random", "deep"))))


@problem(
    "CHOOSE_COURSES",
    "5 3\n0 2\n1 9\n0 4\n3 5\n1 8",
    "2 1\n2 100\n0 1",
    edges=["1 1\n0 1000000"],
    big=2,
)
def _(r, big):
    n = pick(r, big, 9, 2000)
    a = tree(r, n + 1, r.choice(("random", "deep", "wide")) if big else None)
    return text(
        [n, r.randint(1, n)],
        *[[a[i] - 1, r.randint(1, 10**6 if big else 12)] for i in range(2, n + 2)],
    )


@problem(
    "REDUNDANT_CABLES",
    "4 5\n1 2\n3 4\n2 1\n2 3\n4 1",
    "3 1\n1 3",
    edges=["1 1\n1 1"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 8, 40000), pick(r, big, 10, 45000)
    return text([n, m], *[ints(r, 2, 1, n) for _ in range(m)])


@problem("FRIEND_GROUPS", "5 4\n1 2\n3 4\n1 2\n2 3", "2 1\n1 2", big=1)
def _(r, big):
    n, m = pick(r, big, 8, 50000, 2), pick(r, big, 8, 50000)
    return text([n, m], *(pair(r, n) for _ in range(m)))


@problem(
    "MIN_SPANNING_TREE",
    "4 5\n1 2 3\n2 3 1\n1 3 2\n3 4 7\n2 4 9",
    "3 1\n1 2 5",
    edges=["1 0\n", "2 2\n1 2 500000000\n1 2 499999999\n"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 7, 50000), pick(r, big, 10, 50000, 0)
    top = BILLION if big else 9
    joined = tree_edges(r, n) if big or r.random() < 0.6 else []
    rows = [[*e, r.randint(1, top)] for e in joined] + weighted(
        r, n, max(0, m - len(joined)), top
    )
    r.shuffle(rows)
    return text([n, len(rows)], *rows)


@problem(
    "GROWING_CITY",
    "5 3\n1 2\n1 3\n4 5",
    edges=["1 1\n1 1\n", "3 3\n1 2\n2 1\n2 2\n"],
    big=1,
)
def _(r, big):
    n, m = (30000, 28000) if big else (r.randint(1, 8), r.randint(1, 8))
    return text([n, m], *[ints(r, 2, 1, n) for _ in range(m)])


@problem(
    "BROKEN_BRIDGES",
    "4 4\n1 2\n2 3\n3 1\n3 4",
    edges=["2 1\n1 2\n", "2 2\n1 2\n2 1\n"],
    big=1,
)
def _(r, big):
    n, m = (25000, 30000) if big else (r.randint(2, 8), r.randint(1, 9))
    return text([n, m], *[pair(r, n) for _ in range(m)])


@problem(
    "WIDEST_ROAD",
    "4 4 3\n1 2 5\n2 3 8\n1 3 3\n3 1 4\n1 3\n2 3\n1 4",
    edges=["2 0 1\n1 2"],
    big=1,
)
def _(r, big):
    n, m, q = (
        (1000, r.choice((1200, 30000)), 20000)
        if big
        else (r.randint(2, 7), r.randint(0, 9), 5)
    )
    return text(
        [n, m, q],
        *weighted(r, n, m, BILLION if big else 20),
        *[pair(r, n) for _ in range(q)],
    )


@problem(
    "RISING_ISLANDS", "3 3 5\n1 1\n1 3\n1 2\n3 3\n1 2", edges=["1 1 1\n1 1"], big=1
)
def _(r, big):
    n, m, k = (180, 200, 30000) if big else (*ints(r, 2, 1, 5), r.randint(1, 12))
    return text([n, m, k], *[[r.randint(1, n), r.randint(1, m)] for _ in range(k)])


@problem(
    "NEXT_FREE_SEAT",
    "5 4\n2 2 5 5",
    "3 3\n1 1 1",
    edges=["1 1\n1", "50000 50000\n" + "7 " * 49999 + "7"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    m = r.randint(max(1, n * 3 // 4), n)
    top = r.choice((n, max(1, n // 50)))
    return text([n, m], ints(r, m, 1, top))


@problem(
    "EQUAL_OR_NOT",
    "4 4\n1 = 2\n3 ! 1\n2 = 4\n4 = 3",
    "3 2\n1 = 2\n2 ! 3",
    edges=["1 1\n1 ! 1", "1 1\n1 = 1"],
    big=2,
)
def _(r, big):
    n, m = pick(r, big, 7, 30000), pick(r, big, 9, 25000)
    value, sure = (
        ints(r, n + 1, 1, r.choice((3, n))),
        r.choice((1, 0.8, 0.9999 if big else 0.95)),
    )
    rows = []
    for _ in range(m):
        a, b = ints(r, 2, 1, n)
        if value[a] != value[b] and r.random() < 0.5:
            b = a
        equal = (value[a] == value[b]) == (r.random() < sure)
        rows.append([a, "=" if equal else "!", b])
    return text([n, m], *rows)


@problem(
    "TWO_CAMPS", "3 4\n1 1 2\n2 2 3\n1 1 3\n2 1 3", edges=["2 2\n2 1 2\n1 2 1\n"], big=1
)
def _(r, big):
    n, q = (20000, 28000) if big else (r.randint(2, 8), r.randint(1, 12))
    return text([n, q], *[[r.randint(1, 2), *pair(r, n)] for _ in range(q)])


@problem(
    "SINGLE_NUMBER",
    "5\n4 1 2 1 2",
    "1\n0",
    edges=["3\n1000000000000000000 7 1000000000000000000\n"],
    big=1,
)
def _(r, big):
    pairs = pick(r, big, 5, 49999, 0)
    values = set()
    while len(values) < pairs + 1:
        values.add(r.randint(0, 10**18 if big and len(values) < 5000 else 10**6))
    first, *others = r.sample(sorted(values), pairs + 1)
    a = [first, *others, *others]
    r.shuffle(a)
    return text([len(a)], a)


@problem(
    "ALL_SUBSET_XORS",
    "3\n1 2 3",
    "1\n5",
    edges=["2\n0 0\n", "2\n1000000000 73741823\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text([n], ints(r, n, 0, BILLION if big else 30))


@problem(
    "BITS_TO_FLIP",
    "3\n1 2 7",
    "2\n5 5",
    edges=["2\n0 1000000000", "2\n536870912 0"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 60000, 2)
    return text([n], ints(r, n, 0, BILLION if big else 15))


@problem(
    "XOR_UP_TO",
    "3\n3 9\n5 5\n0 7",
    edges=[
        "4\n0 0\n1 1\n0 1000000000000000000\n999999999999999999 1000000000000000000"
    ],
    big=1,
)
def _(r, big):
    t = pick(r, big, 8, 10**4)
    return text([t], *[sorted(ints(r, 2, 0, 10**18 if big else 25)) for _ in range(t)])


@problem(
    "WEIGHTS_OF_TWO",
    "13",
    "8",
    edges=["1", "3", "100000000000000000", "72057594037927935", "36028797018963968"],
)
def _(r, big):
    return text([r.randint(1, 10**17 if big else 200)])


@problem(
    "SUM_OF_XORS",
    "3\n1 2 3",
    "2\n5 5",
    edges=["1\n9\n", text([100000], [0, 1000000] * 50000)],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    return text([n], ints(r, n, 0, 10**6 if big else 15))


@problem(
    "COUNT_ONES",
    "5",
    "16",
    edges=["1\n", "2\n", "1000000000000000\n", "1099511627775\n"],
)
def _(r, big):
    return text([r.randint(1, 10**15 if big else 300)])


@problem(
    "BEST_AND_PAIR",
    "4\n12 10 6 9",
    "2\n1 2",
    edges=["2\n1000000000 1000000000\n", "3\n8 7 7\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000, 2)
    return text([n], ints(r, n, 0, BILLION if big else 60))


@problem(
    "TWO_LONELY_NUMBERS",
    "6\n4 1 2 1 4 7",
    "2\n9 0",
    edges=["2\n1000000000000000000 999999999999999999", "4\n0 0 1 2"],
    big=1,
)
def _(r, big):
    k = pick(r, big, 5, 15000, 0)
    top = 10**18 if big else 30
    a = r.sample(range(top), k + 2)
    a += a[2:]
    r.shuffle(a)
    return text([len(a)], a)


@problem("SUBMASKS", "3 5 3\n1 3 4 0 3\n3 7 4", edges=["1 1 2\n1\n0 1"], big=1)
def _(r, big):
    k, n, q = (
        (17, 40000, 40000)
        if big
        else (r.randint(1, 4), r.randint(1, 9), r.randint(1, 5))
    )
    top = 2**k - 1
    return text(
        [k, n, q],
        [r.randint(0, top) & r.randint(0, top) for _ in range(n)],
        [r.randint(0, top) | r.randint(0, top) for _ in range(q)],
    )
