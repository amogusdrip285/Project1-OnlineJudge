# Wrong: leaves out numbers equal to y.
import sys
from bisect import bisect_left

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
a = sorted(data[2 : n + 2])
queries = data[n + 2 :]
print(
    "\n".join(
        str(bisect_left(a, y) - bisect_left(a, x))
        for x, y in zip(queries[::2], queries[1::2])
    )
)
