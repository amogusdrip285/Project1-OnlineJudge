import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b = read(2)
print(a * b, 2 * (a + b))
