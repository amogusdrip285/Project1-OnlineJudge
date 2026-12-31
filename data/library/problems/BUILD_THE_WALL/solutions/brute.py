import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def steps(a):
    if not a:
        return 0
    low = min(a)
    total, part = low, []
    for h in [*a, low]:
        if h == low:
            total += steps(part)
            part = []
        else:
            part.append(h - low)
    return total


print(steps(read(read(1)[0])))
