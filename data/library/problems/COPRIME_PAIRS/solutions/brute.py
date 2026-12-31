import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations
from math import gcd

print(sum(gcd(x, y) == 1 for x, y in combinations(read(read(1)[0]), 2)))
