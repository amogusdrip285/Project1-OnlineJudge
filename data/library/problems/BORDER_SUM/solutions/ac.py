import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
a = [read(m) for _ in range(n)]
print(sum(map(sum, a)) - sum(sum(row[1:-1]) for row in a[1:-1]))
