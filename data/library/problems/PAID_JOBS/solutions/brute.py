import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
jobs = sorted(read(3) for _ in range(n))


def earn(i, free):
    if i == n:
        return 0
    a, b, p = jobs[i]
    return max(earn(i + 1, free), p + earn(i + 1, b + 1) if a >= free else 0)


print(earn(0, 0))
