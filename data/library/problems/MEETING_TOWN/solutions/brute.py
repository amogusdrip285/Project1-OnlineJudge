import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
homes = read(3)
far = 10**18
dist = [[0 if i == j else far for j in range(n + 1)] for i in range(n + 1)]
for _ in range(m):
    a, b, w = read(3)
    dist[a][b] = dist[b][a] = min(dist[a][b], w)
for k in range(1, n + 1):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
longest, best = min((max(dist[h][x] for h in homes), x) for x in range(1, n + 1))
print(*([best, longest] if longest < far else [-1]))
