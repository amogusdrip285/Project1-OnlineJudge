import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, s = read(2)
print(sum(sum(three) == s for three in combinations(read(n), 3)))
