# Wrong: the town in the middle must be the outer loop.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, q = data[:3]
FAR = float("inf")
d = [[FAR] * (n + 1) for _ in range(n + 1)]
for i in range(n + 1):
    d[i][i] = 0
for i in range(3, 3 + 3 * m, 3):
    a, b, c = data[i : i + 3]
    d[a][b] = d[b][a] = min(d[a][b], c)
for a in range(1, n + 1):
    for b in range(1, n + 1):
        d[a][b] = min(d[a][b], min(map(sum, zip(d[a], d[b]))))
questions = data[3 + 3 * m :]
for x, y in zip(questions[::2], questions[1::2]):
    print(-1 if d[x][y] == FAR else d[x][y])
