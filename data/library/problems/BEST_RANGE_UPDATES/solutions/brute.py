import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = read(n)
for _ in range(q):
    i, x = read(2)
    a[i - 1] = x
    best = now = 0
    for y in a:
        now = max(0, now + y)
        best = max(best, now)
    print(best)
