import sys
from itertools import combinations

s, t = sys.stdin.read().split()
print(sum("".join(c) == t for c in combinations(s, len(t))) if len(t) <= len(s) else 0)
