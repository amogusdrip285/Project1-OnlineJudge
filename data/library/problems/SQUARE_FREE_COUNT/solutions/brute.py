import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
count = 0
for x in range(1, n + 1):
    d = 2
    while d * d <= x and x % (d * d):
        d += 1
    count += d * d > x
print(count)
