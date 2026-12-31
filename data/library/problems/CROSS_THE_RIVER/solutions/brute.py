import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = read(n)


def coins(i):
    return a[i] + max((coins(j) for j in range(max(0, i - k), i)), default=0)


print(coins(n - 1))
