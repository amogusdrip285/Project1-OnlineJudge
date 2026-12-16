import sys

# Correct only when both numbers are non-negative -> some tests pass, some fail (PARTIAL).
a, b = map(int, sys.stdin.read().split())
print(0 if a < 0 or b < 0 else a + b)
