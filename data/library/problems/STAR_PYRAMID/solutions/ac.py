import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
for i in range(n):
    print(" " * (n - 1 - i) + "*" * (2 * i + 1))
