# Dijkstra from each town that is asked about.
import heapq
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, q = data[:3]
near = [{} for _ in range(n + 1)]
for i in range(3, 3 + 3 * m, 3):
    a, b, c = data[i : i + 3]
    if a != b and c < near[a].get(b, float("inf")):
        near[a][b] = near[b][a] = c
known = {}


def distances(start):
    found = {}
    heap = [(0, start)]
    while heap:
        d, a = heapq.heappop(heap)
        if a not in found:
            found[a] = d
            for b, c in near[a].items():
                if b not in found:
                    heapq.heappush(heap, (d + c, b))
    return found


questions = data[3 + 3 * m :]
for x, y in zip(questions[::2], questions[1::2]):
    if x not in known:
        known[x] = distances(x)
    print(known[x].get(y, -1))
