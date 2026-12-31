import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


h, w, n = read(3)
blocked = {tuple(read(2)) for _ in range(n)}
ways = [0] * (w + 1)
ways[1] = 1
for y in range(1, h + 1):
    for x in range(1, w + 1):
        ways[x] = 0 if (y, x) in blocked else ways[x] + (ways[x - 1] if x > 1 else 0)
print(ways[w] % 1000000007)
