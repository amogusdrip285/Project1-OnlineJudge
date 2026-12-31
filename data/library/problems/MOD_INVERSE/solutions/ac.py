import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


t, p = read(2)
for _ in range(t):
    a, b = read(2)
    print(a * pow(b, -1, p) % p)
