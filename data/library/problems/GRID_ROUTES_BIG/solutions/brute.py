import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import comb

for _ in range(read(1)[0]):
    x, y, a, b = read(4)
    print(
        comb(x + y, x) % 1000000007,
        comb(a + b, a) * comb(x - a + y - b, x - a) % 1000000007,
    )
