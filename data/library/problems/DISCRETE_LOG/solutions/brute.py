import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    a, b, p = read(3)
    value, x, seen = 1, 0, set()
    while value not in seen and value != b:
        seen.add(value)
        value = value * a % p
        x += 1
    print(x if value == b else -1)
