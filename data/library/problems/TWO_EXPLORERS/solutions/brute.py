import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
roads = [read(2) for _ in range(m)]
for _ in range(read(1)[0]):
    x, y, z = read(3)
    group = list(range(n + 1))
    for t, (a, b) in enumerate(roads, 1):
        old, new = group[a], group[b]
        group = [new if g == old else g for g in group]
        if sum(g in (group[x], group[y]) for g in group[1:]) >= z:
            print(t)
            break
