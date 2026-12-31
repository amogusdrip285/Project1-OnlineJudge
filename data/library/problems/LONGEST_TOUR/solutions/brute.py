import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, limit = read(3)
walks = [read(3) for _ in range(m)]


def best(x, left):
    if x == n:
        return 1
    found = [best(b, left - t) for a, b, t in walks if a == x and t <= left]
    return 1 + max(found) if any(found) else 0


print(best(1, limit))
