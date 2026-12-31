import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations_with_replacement

n, m, w = read(3)
a = read(n)
best = 0
for starts in combinations_with_replacement(range(n - w + 1), m):
    best = max(
        best, min(x + sum(s <= i < s + w for s in starts) for i, x in enumerate(a))
    )
print(best)
