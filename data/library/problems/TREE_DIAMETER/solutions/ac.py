# For every village, join the two deepest branches below it.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
near = [[] for _ in range(n + 1)]
for a, b in zip(data[1::2], data[2::2]):
    near[a].append(b)
    near[b].append(a)
parent = [0] * (n + 1)
order = [1]
for a in order:
    for b in near[a]:
        if b != parent[a]:
            parent[b] = a
            order.append(b)
depth = [0] * (n + 1)
best = 0
for a in reversed(order):
    up = parent[a]
    best = max(best, depth[up] + depth[a] + 1 if up else 0)
    depth[up] = max(depth[up], depth[a] + 1)
print(best)
