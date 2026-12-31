import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from calendar import monthrange

m, y = read(2)
print(monthrange(y, m)[1])
