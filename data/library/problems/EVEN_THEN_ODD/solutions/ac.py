import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


print(*sorted(read(read(1)[0]), key=lambda x: (x % 2, -x if x % 2 else x)))
