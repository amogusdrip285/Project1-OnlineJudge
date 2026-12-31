import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache

n, k = read(2)
moves = read(k)


@cache
def wins(stones):
    return any(x <= stones and not wins(stones - x) for x in moves)


print("".join("W" if wins(i) else "L" for i in range(1, n + 1)))
