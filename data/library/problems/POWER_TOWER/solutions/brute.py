import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    a, b, c = read(3)
    print(pow(a, b**c, 1000000007))
