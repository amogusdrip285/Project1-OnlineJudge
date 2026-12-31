import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
edges = [read(2) for _ in range(n - 1)]


def best(i, used):
    if i == len(edges):
        return 0
    a, b = edges[i]
    skip = best(i + 1, used)
    return skip if a in used or b in used else max(skip, 1 + best(i + 1, used | {a, b}))


print(best(0, frozenset()))
