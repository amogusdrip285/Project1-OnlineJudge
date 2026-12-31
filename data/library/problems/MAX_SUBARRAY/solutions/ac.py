# Largest difference between a prefix sum and an earlier one.
import sys

prefix = lowest = 0
best = None
for x in map(int, sys.stdin.read().split()[1:]):
    prefix += x
    if best is None or prefix - lowest > best:
        best = prefix - lowest
    lowest = min(lowest, prefix)
print(best)
