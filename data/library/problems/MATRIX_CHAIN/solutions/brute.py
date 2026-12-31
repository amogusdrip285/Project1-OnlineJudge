import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def best(d):
    if len(d) == 2:
        return 0
    return min(
        d[i - 1] * d[i] * d[i + 1] + best(d[:i] + d[i + 1 :])
        for i in range(1, len(d) - 1)
    )


print(best(read(read(1)[0] + 1)))
