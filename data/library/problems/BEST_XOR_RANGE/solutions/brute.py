import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
best = 0
for i in range(n):
    x = 0
    for y in a[i:]:
        x ^= y
        best = max(best, x)
print(best)
