# Reuse the platform that becomes free first.
import heapq
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
busy = []
for arrive, leave in sorted(zip(data[1::2], data[2::2])):
    if busy and busy[0] < arrive:
        heapq.heapreplace(busy, leave)
    else:
        heapq.heappush(busy, leave)
print(len(busy))
