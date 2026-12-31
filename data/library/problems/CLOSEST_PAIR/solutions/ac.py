# Sweep over x and keep the near points sorted by y.
import sys
from bisect import bisect_left, insort
from math import isqrt

data = list(map(int, sys.stdin.buffer.read().split()))
points = sorted(zip(data[1::2], data[2::2]))
best = (points[0][0] - points[1][0]) ** 2 + (points[0][1] - points[1][1]) ** 2
near = []
first = 0
for x, y in points:
    while (x - points[first][0]) ** 2 > best:
        old = points[first]
        near.pop(bisect_left(near, (old[1], old[0])))
        first += 1
    reach = isqrt(best)
    i = bisect_left(near, (y - reach,))
    while i < len(near) and near[i][0] <= y + reach:
        best = min(best, (x - near[i][1]) ** 2 + (y - near[i][0]) ** 2)
        i += 1
    if best == 0:
        break
    insort(near, (y, x))
print(best)
