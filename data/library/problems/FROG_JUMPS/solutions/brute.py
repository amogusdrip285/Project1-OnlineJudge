import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
h = read(n)


def cost(i):
    return min((abs(h[i] - h[j]) + cost(j) for j in range(max(0, i - k), i)), default=0)


print(cost(n - 1))
