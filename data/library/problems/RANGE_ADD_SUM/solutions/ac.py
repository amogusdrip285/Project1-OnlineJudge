# Two Fenwick trees. After adding x from l on, the first i numbers grow by x * i - x * (l - 1).
import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[:2]
start = [0, *accumulate(data[2 : n + 2])]
slope = [0] * (n + 2)
shift = [0] * (n + 2)


def add(i, x):
    s = x * (i - 1)
    while i <= n:
        slope[i] += x
        shift[i] += s
        i += i & -i


def prefix(i):
    a = b = 0
    j = i
    while j:
        a += slope[j]
        b += shift[j]
        j &= j - 1
    return start[i] + a * i - b


at = n + 2
out = []
for _ in range(q):
    l, r = data[at + 1], data[at + 2]
    if data[at] == 1:
        add(l, data[at + 3])
        add(r + 1, -data[at + 3])
        at += 4
    else:
        out.append(prefix(r) - prefix(l - 1))
        at += 3
print("\n".join(map(str, out)))
