import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b = data
best = [0] * (len(b) + 1)
for x in a:
    row = [0]
    for j, y in enumerate(b):
        row.append(best[j] + 1 if x == y else max(best[j + 1], row[j]))
    best = row
print(best[-1])
