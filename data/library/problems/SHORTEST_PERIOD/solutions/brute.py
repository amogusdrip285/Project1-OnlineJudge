import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


s = data[0]
print(next(p for p in range(1, len(s) + 1) if s.startswith(s[p:])))
