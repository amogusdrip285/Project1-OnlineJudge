import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
edges = [read(2) for _ in range(n - 1)]
best = 0
for mask in range(1 << n - 1):
    group = list(range(n + 1))
    for i, (a, b) in enumerate(edges):
        if not mask >> i & 1:
            old, new = group[a], group[b]
            group = [new if g == old else g for g in group]
    if all(group[1:].count(g) % 2 == 0 for g in group[1:]):
        best = max(best, mask.bit_count())
print(best)
