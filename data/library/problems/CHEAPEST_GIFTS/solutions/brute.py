import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, v = read(2)
gifts = [read(2) for _ in range(n)]
totals = {(0, 0)}
for p, value in gifts:
    totals |= {(a + p, b + value) for a, b in totals}
print(min((a for a, b in totals if b >= v), default=-1))
