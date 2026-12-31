import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
rows = [read(m) for _ in range(n)]
for column in zip(*rows):
    print(*column)
