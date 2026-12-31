import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


x, y = read(2)
if x * y == 0:
    print("AXIS")
else:
    print({(1, 1): 1, (0, 1): 2, (0, 0): 3, (1, 0): 4}[int(x > 0), int(y > 0)])
