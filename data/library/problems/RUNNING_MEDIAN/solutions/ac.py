# Keep the list sorted; inserting moves memory, which is quick for 10^5 numbers.
import sys
from bisect import insort

ordered = []
out = []
for i, x in enumerate(map(int, sys.stdin.read().split()[1:])):
    insort(ordered, x)
    out.append(ordered[i // 2])
print(*out)
