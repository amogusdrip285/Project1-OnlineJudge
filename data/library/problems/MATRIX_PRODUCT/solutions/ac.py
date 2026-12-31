import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
a = [read(m) for _ in range(n)]
b = list(zip(*[read(k) for _ in range(m)]))
for row in a:
    print(*[sum(x * y for x, y in zip(row, column)) for column in b])
