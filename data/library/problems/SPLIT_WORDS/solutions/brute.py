import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


s, _, *words = data


def count(rest):
    if not rest:
        return 1
    return sum(count(rest[len(w) :]) for w in words if rest.startswith(w))


print(count(s) % (10**9 + 7))
