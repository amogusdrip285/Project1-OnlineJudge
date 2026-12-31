import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import isqrt

for n in read(read(1)[0]):
    print(isqrt(n))
