import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b = read(2)
if a == 0:
    print("NONE" if b else "ANY")
else:
    print("NONE" if b % a else -b // a)
