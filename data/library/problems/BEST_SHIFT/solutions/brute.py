import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


s, t = data
counts = [sum(x == y for x, y in zip(s[i:], t)) for i in range(len(s) - len(t) + 1)]
print(counts.index(max(counts)) + 1, max(counts))
