import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
fit = [read(n) for _ in range(n)]


def total(free):
    if not free:
        return 0
    i, *rest = free
    return max(fit[i][j] + total([k for k in rest if k != j]) for j in rest)


print(total(range(n)))
