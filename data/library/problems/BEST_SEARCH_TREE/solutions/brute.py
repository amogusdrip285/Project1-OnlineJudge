import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache

n = read(1)[0]
f = read(n)


@cache
def cost(i, j):
    return (
        sum(f[i:j]) + min(cost(i, k) + cost(k + 1, j) for k in range(i, j))
        if i < j
        else 0
    )


print(cost(0, n))
