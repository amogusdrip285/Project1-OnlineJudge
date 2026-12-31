import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


events = []
n = read(1)[0]
for _ in range(n):
    a, b = read(2)
    events += [(a, 1), (b + 1, -1)]
now = best = day = 0
for when, change in sorted(events):
    now += change
    if now > best:
        best, day = now, when
print(best, day)
