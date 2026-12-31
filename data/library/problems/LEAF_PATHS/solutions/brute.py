import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
edges = [read(3) for _ in range(n - 1)]
dist = {1: 0}
while len(dist) < n:
    for a, b, w in edges:
        if a in dist:
            dist.setdefault(b, dist[a] + w)
        elif b in dist:
            dist.setdefault(a, dist[b] + w)
far = max(dist.values())
print(far, min(x for x in dist if dist[x] == far))
