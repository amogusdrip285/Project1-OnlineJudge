import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
best = read(1)
for size in range(2, n + 1):
    row = read(size)
    above = [best[0], *map(max, best, best[1:]), best[-1]]
    best = [x + y for x, y in zip(row, above)]
print(max(best))
