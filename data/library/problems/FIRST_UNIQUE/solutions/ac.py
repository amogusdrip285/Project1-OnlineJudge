import sys

s = sys.stdin.read().strip()
once = [(s.index(c), c) for c in set(s) if s.count(c) == 1]
if once:
    i, c = min(once)
    print(c, i + 1)
else:
    print(-1)
