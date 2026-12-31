# Bit by bit: can the best answer so far also have the next bit?
import sys

a = set(map(int, sys.stdin.read().split()[1:]))
best = 0
for bit in range(29, -1, -1):
    starts = {x >> bit for x in a}
    goal = best >> bit | 1
    if any(goal ^ s in starts for s in starts):
        best |= 1 << bit
print(best)
