import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
roads = [read(2) for _ in range(m)]
dist = [0 if i == 1 else 10**9 for i in range(n + 1)]
for _ in range(n):
    for a, b in roads:
        dist[b] = min(dist[b], dist[a])
        dist[a] = min(dist[a], dist[b] + 1)
print(dist[n] if dist[n] < 10**9 else -1)
