# Heap of (-value, position); positions that left the window are dropped when they surface.
import heapq
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, k = data[:2]
heap = []
out = []
for i, x in enumerate(data[2:]):
    heapq.heappush(heap, (-x, i))
    if i >= k - 1:
        while heap[0][1] <= i - k:
            heapq.heappop(heap)
        out.append(-heap[0][0])
print(*out)
