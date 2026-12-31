import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
edges = [read(2) for _ in range(n - 1)]


def teams(i, used):
    if i == len(edges):
        return 0
    a, b = edges[i]
    best = teams(i + 1, used)
    if a not in used and b not in used:
        best = max(best, 1 + teams(i + 1, used | {a, b}))
    return best


print(teams(0, frozenset()))
