import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


w, h = read(2)
middle = "*" + " " * (w - 2) + "*" if w > 1 else "*"
for y in range(h):
    print("*" * w if y in (0, h - 1) else middle)
