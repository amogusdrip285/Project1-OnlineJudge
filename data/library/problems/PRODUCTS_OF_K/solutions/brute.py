import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
ways = [1] + [0] * k
for a in read(n):
    for i in range(k, 0, -1):
        ways[i] += ways[i - 1] * a
print(ways[k] % 998244353)
