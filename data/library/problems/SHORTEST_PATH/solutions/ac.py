import heapq
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
roads = [[] for _ in range(n + 1)]
for a, b, c in zip(data[2::3], data[3::3], data[4::3]):
    roads[a].append((b, c))
done = [False] * (n + 1)
heap = [(0, 1)]
answer = -1
while heap:
    d, a = heapq.heappop(heap)
    if a == n:
        answer = d
        break
    if done[a]:
        continue
    done[a] = True
    for b, c in roads[a]:
        if not done[b]:
            heapq.heappush(heap, (d + c, b))
print(answer)
