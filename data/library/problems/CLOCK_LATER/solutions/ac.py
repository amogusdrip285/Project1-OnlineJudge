import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


h, m, k = read(3)
m += k
print((h + m // 60) % 24, m % 60)
