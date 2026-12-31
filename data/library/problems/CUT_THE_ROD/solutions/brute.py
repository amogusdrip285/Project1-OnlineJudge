import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
p = [0, *read(n)]


def income(length, largest):
    if length == 0:
        return 0
    return max(p[i] + income(length - i, i) for i in range(min(length, largest), 0, -1))


print(income(n, n))
