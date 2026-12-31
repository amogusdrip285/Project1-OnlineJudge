import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import gcd

g = gcd(*read(2))
small = [d for d in range(1, int(g**0.5) + 1) if g % d == 0]
divisors = sorted({*small, *(g // d for d in small)})
print(len(divisors))
print(*divisors)
