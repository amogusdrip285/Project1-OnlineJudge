import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
print(sorted(i * j for i in range(1, n + 1) for j in range(1, m + 1))[k - 1])
