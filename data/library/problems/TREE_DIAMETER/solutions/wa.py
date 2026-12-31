# Wrong: measures from village 1 only.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
near = [[] for _ in range(n + 1)]
for a, b in zip(data[1::2], data[2::2]):
    near[a].append(b)
    near[b].append(a)
distance = {1: 0}
order = [1]
for a in order:
    for b in near[a]:
        if b not in distance:
            distance[b] = distance[a] + 1
            order.append(b)
print(distance[order[-1]])
