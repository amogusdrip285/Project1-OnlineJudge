import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
groups = [{i} for i in range(1, n + 1)]
for _ in range(m):
    a, b = read(2)
    first = next(g for g in groups if a in g)
    second = next(g for g in groups if b in g)
    if first is not second:
        groups.remove(second)
        first |= second
    print(len(groups), max(map(len, groups)))
