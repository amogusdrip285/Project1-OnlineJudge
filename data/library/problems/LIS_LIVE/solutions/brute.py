import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
best = []
for i, x in enumerate(a):
    best.append(1 + max((best[j] for j in range(i) if a[j] < x), default=0))
print(*(max(best[: i + 1]) for i in range(n)))
