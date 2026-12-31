import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, d = read(2)
books = [read(2) for _ in range(n)]
totals = {(0, 0)}
for a, b in books:
    totals = {(x + a, y) for x, y in totals} | {(x, y + b) for x, y in totals}
print(min(y for x, y in totals if x <= d))
