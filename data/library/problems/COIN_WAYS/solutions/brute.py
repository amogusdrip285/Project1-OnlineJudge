import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, s = read(2)
coins = read(n)


def count(i, rest):
    if i == n:
        return rest == 0
    return sum(count(i + 1, rest - used) for used in range(0, rest + 1, coins[i]))


print(count(0, s) % (10**9 + 7))
