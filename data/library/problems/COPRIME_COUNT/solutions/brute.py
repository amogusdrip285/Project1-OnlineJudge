import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import gcd

for _ in range(read(1)[0]):
    n, m = read(2)
    print(sum(gcd(x, m) == 1 for x in range(1, n + 1)))
