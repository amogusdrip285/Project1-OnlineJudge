import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
towns = read(k)
far = 10**18
dist = [[0 if i == j else far for j in range(n + 1)] for i in range(n + 1)]
for _ in range(m):
    a, b, w = read(3)
    dist[a][b] = dist[b][a] = min(dist[a][b], w)
for z in range(1, n + 1):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            dist[i][j] = min(dist[i][j], dist[i][z] + dist[z][j])
best = min(dist[a][b] for a in towns for b in towns if a != b)
print(best if best < far else -1)
