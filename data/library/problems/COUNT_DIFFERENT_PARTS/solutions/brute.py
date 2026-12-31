import sys
from collections import Counter

k, s = sys.stdin.read().split()
pieces = Counter(s[i : i + int(k)] for i in range(len(s) - int(k) + 1))
print(len(pieces), max(pieces.values()))
