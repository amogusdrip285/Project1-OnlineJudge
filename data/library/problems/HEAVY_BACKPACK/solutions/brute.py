import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, w = read(2)
best = {0: 0}
for _ in range(n):
    weight, value = read(2)
    for load, total in [*best.items()]:
        if load + weight <= w:
            best[load + weight] = max(best.get(load + weight, 0), total + value)
print(max(best.values()))
