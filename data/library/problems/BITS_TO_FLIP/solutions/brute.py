import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

print(sum((x ^ y).bit_count() for x, y in combinations(read(read(1)[0]), 2)))
