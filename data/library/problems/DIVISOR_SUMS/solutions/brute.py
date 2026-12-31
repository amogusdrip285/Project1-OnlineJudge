import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for x in map(int, data[1:]):
    print(sum(d for d in range(1, x + 1) if x % d == 0))
