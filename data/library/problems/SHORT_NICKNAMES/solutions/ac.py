import sys
from collections import Counter

_, *names = sys.stdin.read().split()
starts = Counter(s[:k] for s in names for k in range(1, len(s) + 1))
for s in names:
    print(next(s[:k] for k in range(1, len(s) + 1) if starts[s[:k]] == 1))
