import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
runs = [read(2) for _ in range(m)]


def ways(x):
    return 1 if x == n else sum(ways(b) for a, b in runs if a == x)


print(ways(1) % (10**9 + 7))
