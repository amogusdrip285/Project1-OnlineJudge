import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
dist = {1: {1: 0}}
edges = [read(3) for _ in range(n - 1)]
while len(dist) < n:
    for a, b, w in edges:
        if b in dist:
            a, b = b, a
        if a in dist and b not in dist:
            dist[b] = {x: d + w for x, d in dist[a].items()} | {b: 0}
            for x in dist[b]:
                dist[x][b] = dist[b][x]
print(sum(d <= k for a in dist for b, d in dist[a].items() if a < b))
