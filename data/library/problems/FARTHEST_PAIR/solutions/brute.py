import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
p = [read(2) for _ in range(n)]
print(max((a - c) ** 2 + (b - d) ** 2 for a, b in p for c, d in p))
