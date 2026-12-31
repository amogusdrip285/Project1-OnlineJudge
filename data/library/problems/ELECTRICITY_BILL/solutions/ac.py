import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
total = 0
for size, price in ((50, 1800), (50, 1900), (100, 2200), (10**9, 2800)):
    used = min(n, size)
    total += used * price
    n -= used
print(total)
