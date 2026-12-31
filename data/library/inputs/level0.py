"""Test inputs of the problems of level 0."""

from .common import BILLION, LOWER, grid, ints, pick, problem, put, span, text, word


@problem(
    "A_PLUS_B",
    "3 5",
    "-7 2",
    edges=[
        "1000000000000000000 1000000000000000000\n",
        "0 0\n",
        "-1000000000000000000 -1000000000000000000\n",
        "2147483647 1\n",
    ],
)
def _(r, big):
    limit = 10**18 if big else 1000
    return text(ints(r, 2, -limit, limit))


@problem(
    "MAKE_CHANGE",
    "1888",
    "400",
    edges=["1\n", "4\n", "999\n", "1000000000000\n", "999999999999\n"],
)
def _(r, big):
    return text([r.randint(1, 10**12 if big else 2000)])


@problem(
    "LEAP_YEAR",
    "2024",
    "1900",
    "2000",
    edges=["1\n", "4\n", "100\n", "400\n", "1000000000\n", "999999900\n"],
)
def _(r, big):
    return text(
        [r.randint(1, 10**7) * 100 if r.random() < 0.6 else r.randint(1, BILLION)]
    )


@problem(
    "TRIANGLE_TYPE",
    "3 4 5",
    "2 2 3",
    "1 2 3",
    edges=[
        "7 7 7\n",
        "1 1 2\n",
        "2000000000 2000000000 2000000000\n",
        "9 2 3\n",
        "2 9 3\n",
        "1999999999 2000000000 1500000000\n",
        "5 3 5\n",
        "3 5 5\n",
    ],
)
def _(r, big):
    return text(ints(r, 3, 1, 2 * BILLION if big else 6))


@problem(
    "RECTANGLE",
    "3 5",
    "7 7",
    edges=["1 1\n", "1000000000 1000000000\n", "1 1000000000\n"],
)
def _(r, big):
    return text(ints(r, 2, 1, BILLION if big else 100))


@problem(
    "CLOCK_LATER",
    "9 30 45",
    "23 50 15",
    edges=["0 0 0\n", "23 59 1\n", "0 0 1440\n", "23 59 1000000000\n"],
)
def _(r, big):
    return text(
        [r.randint(0, 23), r.randint(0, 59), r.randint(0, BILLION if big else 3000)]
    )


@problem(
    "ELECTRICITY_BILL",
    "30",
    "120",
    edges=["0\n", "50\n", "51\n", "100\n", "101\n", "200\n", "201\n", "1000000\n"],
)
def _(r, big):
    return text([r.randint(0, 10**6 if big else 260)])


@problem(
    "QUADRANT",
    "3 4",
    "-2 5",
    "0 7",
    edges=["0 0\n", "-1 -1\n", "1 -1\n", "5 0\n", "-1000000000 1000000000\n"],
)
def _(r, big):
    top = BILLION if big else 3
    return text(ints(r, 2, -top, top))


@problem("EVEN_OR_ODD", "8", "-3", edges=["0", "-1000000000", "999999999", "-1"])
def _(r, big):
    return text(ints(r, 1, *((-BILLION, BILLION) if big else (-20, 20))))


@problem(
    "SECONDS_TO_TIME", "3723", "59", edges=["0", "60", "3600", "3599", "1000000000"]
)
def _(r, big):
    return text([r.randint(0, BILLION if big else 20000)])


@problem(
    "MAX_OF_THREE",
    "4 9 2",
    "-5 -7 -5",
    edges=["3 2 1", "1 2 3", "0 0 0", "-1000000000 -999999999 -1000000000"],
)
def _(r, big):
    return text(ints(r, 3, *((-BILLION, BILLION) if big else (-9, 9))))


@problem(
    "BUSES_NEEDED",
    "100 45",
    "90 45",
    edges=["1 1", "1 1000000000000", "1000000000000 1", "1000000000000 999999999999"],
)
def _(r, big):
    return text(ints(r, 2, 1, 10**12 if big else 60))


@problem(
    "DAYS_IN_MONTH",
    "2 2024",
    "2 1900",
    "7 2025",
    edges=["2 2000", "2 2023", "4 1", "6 9999", "9 2024", "11 2024", "8 2024", "12 1"],
)
def _(r, big):
    return text([r.randint(1, 12) if big else 2, r.randint(1, 9999)])


@problem("CHESS_COLORS", "a1 c3", "a1 a2", edges=["h8 a1", "h1 a1", "e4 e4", "b7 g2"])
def _(r, big):
    return text([r.choice("abcdefgh") + str(r.randint(1, 8)) for _ in range(2)])


@problem(
    "LINEAR_EQUATION",
    "2 -6",
    "4 7",
    "0 0",
    edges=[
        "0 5",
        "5 0",
        "-3 9",
        "-1 1000000000",
        "1000000000 -1000000000",
        "3 1000000000",
    ],
)
def _(r, big):
    a = r.randint(1, 30000 if big else 9) * r.choice((-1, 1))
    return text([a, a * r.randint(-30000, 30000) + (r.random() < 0.3)])


@problem(
    "TIME_OVERLAP",
    "10 50 30 90",
    "0 5 5 10",
    edges=["0 1000000000 0 1000000000", "0 10 3 4", "3 4 0 10", "7 9 0 2"],
)
def _(r, big):
    top = BILLION if big else 15
    return text([*sorted(r.sample(range(top), 2)), *sorted(r.sample(range(top), 2))])


@problem("FIZZBUZZ", "15", edges=["1\n", "3\n", "5\n", "10000\n"], big=1)
def _(r, big):
    return text([r.randint(1, 10000 if big else 200)])


@problem(
    "COLLATZ",
    "3",
    "8",
    edges=["1\n", "2\n", "27\n", "159487\n", "704511\n", "837799\n", "1000000\n"],
)
def _(r, big):
    return text([r.randint(1, 10**6 if big else 1000)])


@problem(
    "DIGIT_SUM",
    "2026",
    "7",
    edges=["0\n", "1000000000000000000\n", "999999999999999999\n"],
)
def _(r, big):
    return text([r.randint(0, 10**18 if big else 5000)])


@problem("STAR_PYRAMID", "3", "5", edges=["1\n", "2\n", "60\n"])
def _(r, big):
    return text([r.randint(1, 60 if big else 12)])


@problem(
    "COUNT_DIVISORS",
    "12",
    "7",
    edges=[
        "1\n",
        "1000000000000\n",
        "999999999989\n",
        "999998000001\n",
        "963761198400\n",
    ],
)
def _(r, big):
    return text([r.randint(1, 10**12 if big else 500)])


@problem("TIMES_TABLE", "7", edges=["1\n", "10\n", "1000\n"])
def _(r, big):
    return text([r.randint(1, 1000)])


@problem("SUM_OF_MULTIPLES", "10", "2", edges=["1", "15", "1000000"])
def _(r, big):
    return text([r.randint(1, 10**6 if big else 60)])


@problem("FACTORIAL", "5", "0", edges=["1", "12", "13", "20"])
def _(r, big):
    return text([r.randint(0, 20)])


@problem(
    "POWER_OF_TWO",
    "8",
    "12",
    "1",
    edges=[
        "2",
        "3",
        "576460752303423488",
        "576460752303423487",
        "1000000000000000000",
        "4294967296",
    ],
)
def _(r, big):
    n = 2 ** r.randint(0, 59 if big else 8)
    return text([n if r.random() < 0.6 else r.randint(1, n)])


@problem(
    "REVERSE_NUMBER",
    "1234",
    "-120",
    edges=["0", "7", "1000000000", "-1000000000", "999999999", "123456789"],
)
def _(r, big):
    return text(ints(r, 1, *((-BILLION, BILLION) if big else (-2000, 2000))))


@problem("FIBONACCI_LIST", "7", "1", edges=["2", "47", "48", "90"])
def _(r, big):
    return text([r.randint(1, 90 if big else 20)])


@problem(
    "IS_PRIME",
    "4\n1\n2\n9\n97",
    edges=["3\n999999937\n999950884\n1000000000", "2\n25\n49"],
)
def _(r, big):
    t = 100 if big else 5
    return text(
        [t],
        *[
            [
                r.choice((r.randint(1, BILLION), 999999937, 999999929, 31607**2))
                if big
                else r.randint(1, 60)
            ]
            for _ in range(t)
        ],
    )


@problem(
    "PERFECT_NUMBER",
    "6",
    "8",
    "12",
    edges=[
        "1",
        "28",
        "496",
        "8128",
        "33550336",
        "8589869056",
        "137438691328",
        "1000000000000",
        "36",
    ],
)
def _(r, big):
    return text([r.randint(1, 10**12 if big else 100)])


@problem("STAR_FRAME", "6 4", "2 2", edges=["1 1", "1 5", "5 1", "2 5", "3 3", "60 60"])
def _(r, big):
    return text(ints(r, 2, 1, 60 if big else 9))


@problem(
    "SECOND_LARGEST",
    "5\n7 7 5 3 5",
    "3\n4 4 4",
    edges=["1\n5\n", "2\n-3 -8\n", "2\n-1000000000 1000000000\n", "4\n1 2 3 3\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 10**5)
    return text(
        [n], ints(r, n, -BILLION, BILLION) if r.random() < 0.3 else ints(r, n, -5, 5)
    )


@problem(
    "ROTATE_ARRAY",
    "5 2\n1 2 3 4 5",
    "3 3\n7 8 9",
    edges=["1 1000000000000000000\n4\n", "2 1\n1 2\n", "4 0\n4 3 2 1\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000)
    return text(
        [n, r.randint(0, 10**18 if big else 20)],
        ints(r, n, -BILLION if big else -9, BILLION if big else 9),
    )


@problem(
    "LONGEST_STREAK",
    "7\n1 1 2 2 2 1 1",
    "3\n4 5 6",
    edges=["1\n9\n", "5\n3 3 3 3 3\n", "4\n1 2 2 2\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 12, 10**5)
    return text([n], ints(r, n, 1, 3 if not big else 2))


@problem(
    "MERGE_ROWS",
    "3 4\n1 4 9\n2 4 5 10",
    "2 1\n5 6\n1",
    edges=["1 1\n0\n0\n", "1 3\n9\n1 2 3\n", "3 1\n1 2 3\n9\n"],
    big=1,
)
def _(r, big):
    n, m = pick(r, big, 6, 30000), pick(r, big, 6, 25000)
    top = BILLION if big else 9
    return text([n, m], sorted(ints(r, n, -top, top)), sorted(ints(r, m, -top, top)))


@problem(
    "COUNT_MARKS",
    "6\n7 10 7 3 10 7",
    "1\n0",
    edges=["11\n0 1 2 3 4 5 6 7 8 9 10\n", "3\n10 10 10\n"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 12, 10**5)
    return text([n], ints(r, n, 0, 10))


@problem(
    "FIND_POSITION",
    "5 3\n1 3 7 3 2",
    "3 9\n1 2 3",
    edges=["1 5\n5", "1 5\n4", "2 -1000000000\n-1000000000 -1000000000"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 8, 50000)
    top = r.choice((5, 10**5)) if big else 4
    return text([n, r.randint(-top, top)], ints(r, n, -top, top))


@problem(
    "REVERSE_LIST",
    "6 2 5\n1 2 3 4 5 6",
    "3 1 3\n7 8 9",
    edges=["1 1 1\n4", "2 2 2\n1 2"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 40000)
    return text(
        [n, *span(r, n)], ints(r, n, -BILLION if big else -9, BILLION if big else 9)
    )


@problem(
    "MOVE_ZEROS",
    "6\n0 3 0 -1 5 0",
    "2\n1 2",
    edges=["1\n0", "3\n0 0 0", "3\n0 0 1"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    top = BILLION if big else 5
    return text([n], [x if r.random() < 0.6 else 0 for x in ints(r, n, -top, top)])


@problem(
    "IS_SORTED", "5\n1 3 3 2 9", "3\n4 4 7", edges=["1\n5", "2\n2 1", "3\n1 2 1"], big=2
)
def _(r, big):
    n = pick(r, big, 8, 50000)
    a = sorted(ints(r, n, 1, BILLION if big else 9))
    if r.random() < 0.7:
        i = r.randrange(n)
        a[i] = max(1, a[i] - r.randint(1, 9))
    return text([n], a)


@problem(
    "COUNT_PEAKS",
    "7\n1 5 2 8 8 3 4",
    "5\n1 3 2 4 1",
    edges=["1\n5", "2\n1 2", "3\n9 1 9", "3\n0 9000 0"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 10, 50000)
    return text([n], ints(r, n, 0, 9000 if big else 5))


@problem(
    "MOST_FREQUENT",
    "6\n3 1 3 2 1 5",
    "1\n1000",
    edges=["2\n9 8", "3\n0 0 1", "4\n1000 1000 0 5"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 10**5)
    return text([n], ints(r, n, 0, 1000 if big else 4))


@problem("EVEN_THEN_ODD", "6\n5 2 9 4 1 8", "2\n3 7", edges=["1\n0", "3\n6 4 2"], big=1)
def _(r, big):
    n = pick(r, big, 9, 40000)
    return text([n], ints(r, n, 0, BILLION if big else 12))


@problem(
    "BUY_LOW_SELL_HIGH",
    "6\n7 1 5 3 6 4",
    "3\n9 5 2",
    edges=["1\n5", "2\n1 1000000000", "2\n1000000000 1"],
    big=1,
)
def _(r, big):
    n = pick(r, big, 9, 50000)
    return text([n], ints(r, n, 1, BILLION if big else 20))


@problem(
    "SPIRAL_MATRIX",
    "3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12",
    "1 1\n-5",
    edges=["1 5\n1 2 3 4 5\n", "4 1\n1\n2\n3\n4\n", "2 2\n1 2\n3 4\n"],
    big=1,
)
def _(r, big):
    n, m = (200, 200) if big else ints(r, 2, 1, 6)
    return text(
        [n, m],
        *(
            ints(r, m, -BILLION if big else -9, BILLION if big else 99)
            for _ in range(n)
        ),
    )


@problem(
    "TRANSPOSE",
    "2 3\n1 2 3\n4 5 6",
    "1 1\n5",
    edges=["1 4\n1 2 3 4\n", "3 1\n1\n2\n3\n"],
    big=1,
)
def _(r, big):
    n, m = (250, 180) if big else ints(r, 2, 1, 6)
    return text([n, m], *[ints(r, m, -99, 99) for _ in range(n)])


@problem(
    "MAGIC_SQUARE",
    "3\n2 7 6\n9 5 1\n4 3 8",
    "2\n1 2\n3 4",
    edges=["1\n-5\n", "3\n1 2 3\n2 3 1\n3 1 2\n", "2\n4 4\n4 4\n"],
)
def _(r, big):
    n = pick(r, big, 5, 99)
    n += 1 - n % 2
    a, b = r.randint(1, 1000), r.randint(-50, 50)
    square = [
        [((i + j + n // 2) % n * n + (i + 2 * j + n - 3) % n) * a + b for j in range(n)]
        for i in range(n)
    ]
    if r.random() < 0.5:
        i, j = r.randrange(n), r.randrange(n)
        square[i][j] += r.choice((-1, 1))
    return text([n], *square)


@problem(
    "ROW_COLUMN_SUMS",
    "2 3\n1 2 3\n4 5 6",
    "1 1\n-7",
    edges=["3 1\n1000000000\n1000000000\n1000000000"],
    big=1,
)
def _(r, big):
    n, m = (150, 200) if big else ints(r, 2, 1, 5)
    top = BILLION if big else 9
    return text([n, m], *[ints(r, m, -top, top) for _ in range(n)])


@problem(
    "DIAGONAL_SUMS",
    "3\n1 2 3\n4 5 6\n9 8 9",
    "1\n5",
    edges=[
        "2\n1000000000 -1000000000\n-1000000000 1000000000",
        "2\n-1000000000 1000000000\n1000000000 -1000000000",
    ],
    big=1,
)
def _(r, big):
    n = pick(r, big, 5, 150)
    top = BILLION if big else 9
    return text([n], *[ints(r, n, -top, top) for _ in range(n)])


@problem(
    "ROTATE_GRID",
    "2 3\nabc\ndef",
    "3 1\n#\n.\n#",
    edges=["1 1\nx", "1 5\nhello"],
    big=1,
)
def _(r, big):
    n, m = (200, 300) if big else ints(r, 2, 1, 6)
    return text([n, m], *[word(r, m, "#.oX" if big else "abcdef") for _ in range(n)])


@problem(
    "MINESWEEPER",
    "3 4\n*...\n..*.\n....",
    "1 3\n*.*",
    edges=["1 1\n.", "1 1\n*", "3 3\n***\n*.*\n***"],
    big=1,
)
def _(r, big):
    n, m = (300, 300) if big else ints(r, 2, 1, 6)
    return text([n, m], *grid(r, n, m, "*.", [1, 3]))


@problem("CHECKERBOARD", "2 3 2", "3 3 1", edges=["1 1 1", "20 20 20", "1 1 20"], big=1)
def _(r, big):
    return text(ints(r, 3, 1, 20 if big else 5))


@problem(
    "SYMMETRIC_TABLE", "3\n1 2 3\n2 5 6\n3 6 9", "2\n1 2\n3 4", edges=["1\n7"], big=2
)
def _(r, big):
    n = pick(r, big, 5, 180)
    a = [ints(r, n, 0, BILLION if big else 3) for _ in range(n)]
    for i in range(n):
        for j in range(i):
            a[i][j] = a[j][i]
    for _ in range(r.randint(0, 3)):
        a[r.randrange(n)][r.randrange(n)] = 5
    return text([n], *a)


@problem(
    "TIC_TAC_TOE",
    "XOX\n.XO\nO.X",
    "XO.\n...\n...",
    "XOX\nXOO\nOXX",
    edges=[
        "...\n...\n...",
        "OXX\nXOX\n..O",
        "XXO\nXO.\nO..",
        "XO.\nXO.\nX..",
        "XX.\nOOO\nX..",
    ],
)
def _(r, big):
    board, order = ["."] * 9, r.sample(range(9), 9)
    wins = ["012", "345", "678", "036", "147", "258", "048", "246"]
    for turn in range(r.randint(3, 9)):
        board[order[turn]] = "XO"[turn % 2]
        if any(
            board[int(a)] != "." and board[int(a)] == board[int(b)] == board[int(c)]
            for a, b, c in wins
        ):
            break
    return text(*("".join(board[i : i + 3]) for i in (0, 3, 6)))


@problem(
    "BORDER_SUM",
    "3 4\n1 1 1 1\n1 9 9 1\n1 1 1 1",
    "1 3\n1 2 3",
    edges=["1 1\n5", "3 1\n1\n2\n3", "2 2\n1 2\n3 4"],
    big=1,
)
def _(r, big):
    n, m = (150, 170) if big else ints(r, 2, 1, 5)
    top = BILLION if big else 9
    return text([n, m], *[ints(r, m, -top, top) for _ in range(n)])


@problem(
    "MATRIX_PRODUCT",
    "2 3 2\n1 2 3\n4 5 6\n1 0\n0 1\n1 1",
    "1 1 1\n7\n-6",
    edges=["1 3 1\n1 2 3\n4\n5\n6\n"],
    big=1,
)
def _(r, big):
    n, m, k = (100, 100, 100) if big else ints(r, 3, 1, 4)
    top = 10**6 if big else 9
    return text(
        [n, m, k],
        *[ints(r, m, -top, top) for _ in range(n)],
        *[ints(r, k, -top, top) for _ in range(m)],
    )


@problem(
    "GAME_OF_LIFE",
    "5 5 1\n.....\n..#..\n..#..\n..#..\n.....",
    "4 4 3\n.#..\n..#.\n###.\n....",
    edges=["1 1 1\n#\n", "2 2 5\n##\n##\n", "1 3 0\n#.#\n"],
)
def _(r, big):
    n, m = (50, 50) if big else ints(r, 2, 1, 7)
    return text(
        [n, m, r.randint(80, 100) if big else r.randint(0, 5)],
        *grid(r, n, m, "#.", [1, 2]),
    )


@problem(
    "PALINDROME_CHECK",
    "Was it a car, or a cat I saw?",
    "Hello, world!",
    edges=["a\n", "?!\n", "1a2\n", "12 21\n", "No lemon, no melon\n", "ab\n", "0P\n"],
)
def _(r, big):
    n = pick(r, big, 12, 49000)
    half = word(
        r, n, "aAbB1 ,." if not big else LOWER + LOWER.upper() + "0123456789 ,.!"
    )
    line = half + half[::-1].swapcase()
    if r.random() < 0.4:
        line = put(line, r.randrange(n), "7")
    return line.replace(" ", "-", 1) + "\n"


@problem(
    "CAESAR_CIPHER",
    "3\nVeni, vidi, vici!",
    "27\nxyz XYZ",
    edges=["0\nNothing changes.\n", "1000000000\nzZaA\n", "26\nsame\n"],
)
def _(r, big):
    n = pick(r, big, 30, 10**5 - 2)
    middle = word(r, n, LOWER + LOWER.upper() + "0123 ,.!?")
    return text([r.randint(0, BILLION)], "a" + middle + "Z")


@problem(
    "COUNT_VOWELS", "Hello, World!", "Rhythm", edges=["AEIOU aeiou\n", "x\n"], big=1
)
def _(r, big):
    n = pick(r, big, 20, 10**5)
    return (
        "A" + word(r, n - 1, LOWER + LOWER.upper() + "0123456789 .,!?") + "\n"
        if big
        else "b" + word(r, n, "aEiOuxYz .!") + "\n"
    )


@problem(
    "RUN_LENGTH", "aaabcc", "z", edges=["ab\n", "aaaaaaaaaaaa\n", "abababa\n"], big=1
)
def _(r, big):
    out, n = [], pick(r, big, 6, 9000)
    for _ in range(n):
        out.append(
            r.choice(LOWER[:3] if not big else LOWER) * r.randint(1, 20 if big else 4)
        )
    return "".join(out)[: 10**5] + "\n"


@problem(
    "REVERSE_WORDS",
    "I like green apples",
    "one   two",
    edges=["single\n", "a b\n"],
    big=1,
)
def _(r, big):
    return (
        "".join(
            word(r, r.randint(1, 9)) + " " * r.randint(1, 3)
            for _ in range(pick(r, big, 6, 12000))
        ).strip()
        + "\n"
    )


@problem(
    "ANAGRAMS",
    "3\nlisten silent\nabc abd\naab abb",
    edges=["1\na a\n", "2\na aa\nab ba\n"],
    big=1,
)
def _(r, big):
    rows = []
    for _ in range(pick(r, big, 5, 1000)):
        a = word(r, r.randint(1, 45 if big else 5), LOWER[:4])
        b = "".join(r.sample(a, len(a)))
        if r.random() < 0.5:
            b = put(b, r.randrange(len(b)), r.choice(LOWER[:4]))
        rows.append([a, b])
    return text([len(rows)], *rows)


@problem(
    "BINARY_TO_DECIMAL",
    "1101",
    "100000",
    edges=["0\n", "1\n", "000101\n", "1" * 60 + "\n"],
)
def _(r, big):
    return word(r, 60 if big else r.randint(1, 12), "01") + "\n"


@problem(
    "COUNT_WORDS",
    "Practice makes perfect.",
    "  two   words  ",
    edges=["a", "   ", " x", "x ", "a b c d e"],
    big=1,
)
def _(r, big):
    return text(word(r, 90000 if big else r.randint(1, 14), "abcdEF1.,   "))


@problem("CAPITALIZE", "  nGUYEN  vaN aN ", "alice", edges=["A", " z", "aB cD"])
def _(r, big):
    return text("x" + word(r, 990 if big else r.randint(1, 20), "abcdeABCDE  "))


@problem("FIRST_UNIQUE", "swiss", "aabb", edges=["a", "aab", "zxyzxy"])
def _(r, big):
    s = word(r, 99998 if big else r.randint(1, 9), LOWER[:20] if big else "abcde")
    return text(s + ("xy" if big and r.random() < 0.7 else ""))


@problem(
    "PANGRAM",
    "The quick brown fox jumps over the lazy dog.",
    "Hello, world!",
    edges=["abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXY", "123"],
)
def _(r, big):
    return text(
        "a" + word(r, r.randint(60, 200) if big else 40, LOWER + LOWER.upper() + " .,1")
    )


@problem(
    "LONGEST_WORD",
    "Learning to code is fun",
    "one two six",
    edges=["a", "a bb cc"],
    big=1,
)
def _(r, big):
    return text(
        [
            word(r, r.randint(1, 12 if big else 4), LOWER[:9])
            for _ in range(12000 if big else r.randint(1, 6))
        ]
    )


@problem(
    "PASSWORD_CHECK",
    "Hello_World_2025",
    "hello",
    edges=["aB3$567", "aB3$5678", "********", "Z", "0"],
)
def _(r, big):
    return text(
        word(
            r,
            r.randint(7, 100) if big else r.randint(1, 10),
            r.choice(("aB3$xY", "ab1", "AB#")),
        )
    )


@problem(
    "COMPARE_VERSIONS",
    "1.9\n1.10",
    "2.0\n2",
    "3.1.4\n3.1",
    edges=["01.1\n1.001", "999999999\n999999998.9", "0\n0.0.0.1", "1.0.1\n1"],
)
def _(r, big):
    first = ints(r, 50 if big else r.randint(1, 4), 0, 10**9 - 1 if big else 11)
    second = first[: r.randint(1, len(first))] + ints(
        r, 0 if big else r.randint(0, 2), 0, 1
    )
    if r.random() < 0.4:
        second[-1] = r.randint(0, 12)
    return text(*(".".join(map(str, v)) for v in r.sample([first, second], 2)))
