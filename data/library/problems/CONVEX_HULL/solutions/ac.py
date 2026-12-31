# Graham scan: sort the points by their angle around the first one.
import sys
from functools import cmp_to_key

data = list(map(int, sys.stdin.buffer.read().split()))
points = sorted(zip(data[1::2], data[2::2]))
ox, oy = points[0]


def compare(p, q):
    cross = (q[0] - ox) * (p[1] - oy) - (q[1] - oy) * (p[0] - ox)
    if cross:
        return cross
    return abs(p[0] - ox) + abs(p[1] - oy) - abs(q[0] - ox) - abs(q[1] - oy)


hull = [points[0]]
for x, y in sorted(points[1:], key=cmp_to_key(compare)):
    while len(hull) > 1:
        (ax, ay), (bx, by) = hull[-2:]
        if (bx - ax) * (y - ay) - (by - ay) * (x - ax) > 0:
            break
        hull.pop()
    hull.append((x, y))
print(len(hull))
print("\n".join(f"{x} {y}" for x, y in hull))
