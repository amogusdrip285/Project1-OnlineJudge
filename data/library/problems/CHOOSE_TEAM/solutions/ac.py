import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, k = read(2)
for team in combinations(range(1, n + 1), k):
    print(*team)
