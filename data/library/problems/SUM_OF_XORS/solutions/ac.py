import sys

a = list(map(int, sys.stdin.read().split()[1:]))
total = 0
for bit in range(20):
    ones = sum([x >> bit & 1 for x in a])
    total += ones * (len(a) - ones) * 2**bit
print(total)
