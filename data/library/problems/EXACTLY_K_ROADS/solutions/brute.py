import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
roads = [read(3) for _ in range(m)]
best = {1: 0}
for _ in range(k):
    after = {}
    for a, b, w in roads:
        if a in best and best[a] + w < after.get(b, 10**18):
            after[b] = best[a] + w
    best = after
print(best.get(n, -1))
