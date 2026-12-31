import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


print("ODD" if read(1)[0] % 2 else "EVEN")
