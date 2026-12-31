import sys

values = sorted(set(map(int, sys.stdin.read().split()[1:])))
print(values[-2] if len(values) > 1 else "NONE")
