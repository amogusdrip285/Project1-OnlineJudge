# Heavy paths: jump from the top of one path to the path above it.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[:2]
near = [[] for _ in range(n + 1)]
for a, b in zip(data[2 : 2 * n : 2], data[3 : 2 * n : 2]):
    near[a].append(b)
    near[b].append(a)
parent = [0] * (n + 1)
depth = [0] * (n + 1)
order = [1]
for a in order:
    for b in near[a]:
        if b != parent[a]:
            parent[b] = a
            depth[b] = depth[a] + 1
            order.append(b)
size = [1] * (n + 1)
heavy = [0] * (n + 1)
size[0] = 0
for a in reversed(order[1:]):
    p = parent[a]
    size[p] += size[a]
    if size[a] > size[heavy[p]] or not heavy[p]:
        heavy[p] = a
top = [0] * (n + 1)
for a in order:
    top[a] = top[parent[a]] if a != 1 and heavy[parent[a]] == a else a
out = []
for a, b in zip(data[2 * n :: 2], data[2 * n + 1 :: 2]):
    total = depth[a] + depth[b]
    while top[a] != top[b]:
        if depth[top[a]] < depth[top[b]]:
            b = parent[top[b]]
        else:
            a = parent[top[a]]
    out.append(total - 2 * min(depth[a], depth[b]))
print("\n".join(map(str, out)))
