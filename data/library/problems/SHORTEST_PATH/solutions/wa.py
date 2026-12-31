# Wrong: counts roads instead of adding up their lengths.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
roads = [[] for _ in range(n + 1)]
for a, b, c in zip(data[2::3], data[3::3], data[4::3]):
    roads[a].append((b, c))
distance = {1: 0}
order = [1]
for a in order:
    for b, c in roads[a]:
        if b not in distance:
            distance[b] = distance[a] + c
            order.append(b)
print(distance.get(n, -1))
