import sys
from itertools import combinations

number, k = sys.stdin.read().split()
rest = len(number) - int(k)
print(min(int("".join(c) or 0) for c in combinations(number, rest)))
