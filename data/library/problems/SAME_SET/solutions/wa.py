# Wrong: different cards can have the same sum.
import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[:2]
p = [0, *accumulate(data[2 : n + 2])]
for a, b, k in zip(data[n + 2 :: 3], data[n + 3 :: 3], data[n + 4 :: 3]):
    print("YES" if p[a + k - 1] - p[a - 1] == p[b + k - 1] - p[b - 1] else "NO")
