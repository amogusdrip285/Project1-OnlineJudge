import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k, e = read(3)
ways = {k: 1}
for _ in range(n):
    after = {}
    for coins, count in ways.items():
        for c in (coins - 1, coins + 1):
            if c >= 0:
                after[c] = after.get(c, 0) + count
    ways = after
print(ways.get(e, 0) % 1000000007)
