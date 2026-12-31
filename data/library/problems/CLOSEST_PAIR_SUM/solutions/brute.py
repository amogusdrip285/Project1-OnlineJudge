import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, t = read(2)
print(min((x + y for x, y in combinations(read(n), 2)), key=lambda s: (abs(s - t), s)))
