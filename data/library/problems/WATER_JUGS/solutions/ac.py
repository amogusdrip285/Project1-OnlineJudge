import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b, c = read(3)


def pour(first, second):
    """Fill the first jug, pour into the second, empty the second when it is full."""
    x = y = steps = 0
    while steps <= 4 * (a + b):
        if c in (x, y):
            return steps
        if x == 0:
            x = first
        elif y == second:
            y = 0
        else:
            moved = min(x, second - y)
            x, y = x - moved, y + moved
        steps += 1
    return 10**9


best = min(pour(a, b), pour(b, a))
print(best if best < 10**9 else -1)
