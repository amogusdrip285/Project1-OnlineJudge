import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
roads = [read(2) for _ in range(m)]
best = m
for group in range(1 << n - 2):
    near = {1} | {i + 2 for i in range(n - 2) if group >> i & 1}
    best = min(best, sum((a in near) != (b in near) for a, b in roads))
print(best)
