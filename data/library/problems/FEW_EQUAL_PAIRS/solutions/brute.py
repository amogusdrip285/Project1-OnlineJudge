import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache

n, k = read(2)
a = read(n)


def pairs(part):
    return sum(x == y for i, x in enumerate(part) for y in part[:i])


@cache
def best(end, parts):
    if parts == 1:
        return pairs(a[:end])
    return min(best(i, parts - 1) + pairs(a[i:end]) for i in range(parts - 1, end))


print(best(n, k))
