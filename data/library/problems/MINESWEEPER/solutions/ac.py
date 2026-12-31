import sys

n, m, *rows = sys.stdin.read().split()
n, m = int(n), int(m)
count = [[0] * (m + 2) for _ in range(n + 2)]
for y, row in enumerate(rows, 1):
    for x, c in enumerate(row, 1):
        if c == "*":
            for v in (y - 1, y, y + 1):
                for u in (x - 1, x, x + 1):
                    count[v][u] += 1
for y, row in enumerate(rows, 1):
    print("".join("*" if c == "*" else str(count[y][x]) for x, c in enumerate(row, 1)))
