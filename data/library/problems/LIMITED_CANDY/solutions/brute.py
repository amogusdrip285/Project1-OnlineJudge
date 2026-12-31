import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
ways = [1] + [0] * n
for limit in read(k):
    ways = [sum(ways[max(0, s - limit) : s + 1]) for s in range(n + 1)]
print(ways[n] % 1000000007)
