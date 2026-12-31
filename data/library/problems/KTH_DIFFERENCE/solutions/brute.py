import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, k = read(2)
print(sorted(abs(x - y) for x, y in combinations(read(n), 2))[k - 1])
