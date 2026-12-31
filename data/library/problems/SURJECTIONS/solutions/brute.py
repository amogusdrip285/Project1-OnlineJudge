import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
# ways[j]: j boxes are used
ways = [1] + [0] * k
for _ in range(n):
    ways = [0] + [ways[j] * j + ways[j - 1] * (k - j + 1) for j in range(1, k + 1)]
print(ways[k] % 1000000007)
