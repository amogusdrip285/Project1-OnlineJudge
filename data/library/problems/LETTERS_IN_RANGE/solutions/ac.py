import sys
from bisect import bisect_left, bisect_right

s, _, *asked = sys.stdin.read().split()
places = {}
for i, c in enumerate(s, 1):
    places.setdefault(c, []).append(i)
for left, right, c in zip(*[iter(asked)] * 3):
    at = places.get(c, [])
    print(bisect_right(at, int(right)) - bisect_left(at, int(left)))
