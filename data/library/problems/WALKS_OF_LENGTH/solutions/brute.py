import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
roads = [read(2) for _ in range(m)]
ways = [0, 1] + [0] * (n - 1)
for _ in range(k):
    after = [0] * (n + 1)
    for a, b in roads:
        after[b] += ways[a]
    ways = [x % (10**9 + 7) for x in after]
print(ways[n])
