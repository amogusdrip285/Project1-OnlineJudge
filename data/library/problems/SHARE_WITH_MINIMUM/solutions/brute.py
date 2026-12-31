import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
least = read(k)


def ways(left, i):
    if i == k:
        return int(left == 0)
    return sum(ways(left - x, i + 1) for x in range(least[i], left + 1))


print(ways(n, 0) % 1000000007)
