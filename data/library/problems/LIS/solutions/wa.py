# Wrong: allows equal numbers.
import sys
from bisect import bisect_right

ends = []
for x in map(int, sys.stdin.read().split()[1:]):
    i = bisect_right(ends, x)
    ends[i : i + 1] = [x]
print(len(ends))
