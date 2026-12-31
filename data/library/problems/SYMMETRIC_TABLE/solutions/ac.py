import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = [read(n) for _ in range(n)]
wrong = sum(x != y for row, column in zip(a, zip(*a)) for x, y in zip(row, column))
print(wrong // 2 or "YES")
