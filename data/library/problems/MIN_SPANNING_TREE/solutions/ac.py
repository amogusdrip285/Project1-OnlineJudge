# Prim: grow one network, always over the cheapest road that leaves it.
import heapq
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
near = [[] for _ in range(n + 1)]
for a, b, c in zip(data[2::3], data[3::3], data[4::3]):
    near[a].append((c, b))
    near[b].append((c, a))
inside = [False] * (n + 1)
heap = [(0, 1)]
total = joined = 0
while heap:
    c, a = heapq.heappop(heap)
    if inside[a]:
        continue
    inside[a] = True
    joined += 1
    total += c
    for road in near[a]:
        if not inside[road[1]]:
            heapq.heappush(heap, road)
print(total if joined == n else "IMPOSSIBLE")
