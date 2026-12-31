import itertools
import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
best = 0
for mask in range(1, 1 << n):
    picked = [x for i, x in enumerate(a) if mask >> i & 1]
    if all(x < y for x, y in itertools.pairwise(picked)):
        best = max(best, sum(picked))
print(best)
