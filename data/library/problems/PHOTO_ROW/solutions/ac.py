import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
bad = set()
for _ in range(m):
    a, b = read(2)
    bad |= {(a - 1, b - 1), (b - 1, a - 1)}
ways = {(1 << i, i): 1 for i in range(n)}
for _ in range(n - 1):
    after = {}
    for (seen, i), count in ways.items():
        for j in range(n):
            if not seen >> j & 1 and (i, j) not in bad:
                key = seen | 1 << j, j
                after[key] = after.get(key, 0) + count
    ways = after
print(sum(ways.values()))
