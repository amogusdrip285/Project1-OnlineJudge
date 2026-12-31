# Wrong: takes the larger of the two middle numbers.
import sys
from bisect import insort

ordered = []
out = []
for i, x in enumerate(map(int, sys.stdin.read().split()[1:])):
    insort(ordered, x)
    out.append(ordered[(i + 1) // 2])
print(*out)
