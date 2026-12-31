import itertools
import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a = sorted(map(int, data[1:]))
print(min(y - x for x, y in itertools.pairwise(a)))
