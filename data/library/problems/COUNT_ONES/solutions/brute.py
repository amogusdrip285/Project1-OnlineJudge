import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


print(sum(x.bit_count() for x in range(1, read(1)[0] + 1)))
