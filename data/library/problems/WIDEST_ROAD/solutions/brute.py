import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, q = read(3)
best = [[-1] * (n + 1) for _ in range(n + 1)]
for _ in range(m):
    a, b, w = read(3)
    best[a][b] = best[b][a] = max(best[a][b], w)
for k in range(1, n + 1):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            best[i][j] = max(best[i][j], min(best[i][k], best[k][j]))
for _ in range(q):
    a, b = read(2)
    print(best[a][b])
