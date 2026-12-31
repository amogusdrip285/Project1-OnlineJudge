import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[:2]
prefix = [0, *accumulate(data[2 : n + 2])]
queries = data[n + 2 :]
print(
    "\n".join(
        str(prefix[r] - prefix[l - 1]) for l, r in zip(queries[::2], queries[1::2])
    )
)
