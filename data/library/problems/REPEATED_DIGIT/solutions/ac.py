import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


d, n, m = read(3)
print((pow(10, n, 9 * m) - 1) // 9 * d % m)
