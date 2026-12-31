import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    n, k, m = read(3)
    ways = [1] + [0] * n
    for _ in range(k):
        # ways[x]: x sweets for the children so far, each with at least m
        ways = [sum(ways[: max(0, x - m + 1)]) for x in range(n + 1)]
    print(ways[n] % (10**9 + 7))
