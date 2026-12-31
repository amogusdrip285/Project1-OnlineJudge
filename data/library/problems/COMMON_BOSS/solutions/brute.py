import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
boss = [0, 0, *read(n - 1)]


def way(x):
    return [x, *way(boss[x])] if x else []


for _ in range(q):
    a, b = map(way, read(2))
    x = next(x for x in a if x in b)
    print(x, len(way(x)) - 1)
