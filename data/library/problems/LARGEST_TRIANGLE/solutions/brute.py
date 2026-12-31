import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

a = sorted(read(read(1)[0]))
print(max((x + y + z for x, y, z in combinations(a, 3) if x + y > z), default=-1))
