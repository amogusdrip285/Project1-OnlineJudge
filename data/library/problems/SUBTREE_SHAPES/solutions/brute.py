import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

n = read(1)[0]
parent = [0, 0, *read(n - 1)]


def shape(x):
    return (
        "(" + "".join(sorted(shape(y) for y in range(2, n + 1) if parent[y] == x)) + ")"
    )


shapes = Counter(shape(x) for x in range(1, n + 1))
print(len(shapes), max(shapes.values()))
