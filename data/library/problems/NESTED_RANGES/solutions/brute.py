import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = [read(2) for _ in range(n)]
print(*(sum(x[0] <= y[0] and y[1] <= x[1] for y in a) - 1 for x in a))
print(*(sum(y[0] <= x[0] and x[1] <= y[1] for y in a) - 1 for x in a))
