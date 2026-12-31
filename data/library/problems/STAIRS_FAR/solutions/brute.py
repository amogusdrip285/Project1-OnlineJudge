import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
moves = read(k)
ways = [0] * 29 + [1]  # the last 30 steps
for _ in range(n):
    ways = [*ways[1:], sum(ways[-x] for x in moves) % (10**9 + 7)]
print(ways[-1])
