# Wrong: subtracts the corner twice.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, q = data[:3]
p = [[0] * (m + 1) for _ in range(n + 1)]
at = 3
for i in range(1, n + 1):
    for j in range(1, m + 1):
        p[i][j] = data[at] + p[i - 1][j] + p[i][j - 1] - p[i - 1][j - 1]
        at += 1
for i in range(at, at + 4 * q, 4):
    r1, c1, r2, c2 = data[i : i + 4]
    print(p[r2][c2] - p[r1 - 1][c2] - p[r2][c1 - 1])
