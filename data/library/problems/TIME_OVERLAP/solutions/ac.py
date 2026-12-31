import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b, c, d = read(4)
print(len(range(max(a, c), min(b, d))))
