import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import product

n, m, k = read(3)
roads = [read(4) for _ in range(m)]
best = -1
for load in product(*(range(min(k, r) + 1) for _, _, r, _ in roads)):
    rest = [0] * (n + 1)
    rest[1], rest[n] = k, -k
    for (a, b, _, _), x in zip(roads, load, strict=True):
        rest[a] -= x
        rest[b] += x
    price = sum(x * road[3] for x, road in zip(load, roads, strict=True))
    if not any(rest) and (best < 0 or price < best):
        best = price
print(best)
