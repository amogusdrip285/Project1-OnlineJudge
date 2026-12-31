import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    a, b, m = read(3)
    print(a * b % m)
