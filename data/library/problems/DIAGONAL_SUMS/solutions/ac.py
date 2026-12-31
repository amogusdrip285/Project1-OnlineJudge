import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = [read(n) for _ in range(n)]
print(abs(sum(a[i][i] for i in range(n)) - sum(a[i][n - 1 - i] for i in range(n))))
