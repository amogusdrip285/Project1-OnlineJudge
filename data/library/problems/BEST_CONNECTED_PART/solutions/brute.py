import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
value = [0, *read(n)]
edges = [read(2) for _ in range(n - 1)]
best = max(value[1:])
for mask in range(1, 1 << n):
    part = [i for i in range(1, n + 1) if mask >> i - 1 & 1]
    # A part of a tree is connected exactly if it has one edge fewer than nodes.
    if sum(a in part and b in part for a, b in edges) == len(part) - 1:
        best = max(best, sum(value[i] for i in part))
print(best)
