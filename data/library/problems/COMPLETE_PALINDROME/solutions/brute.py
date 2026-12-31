import sys

s = sys.stdin.read().strip()
print(next(t for t in (s + s[:k][::-1] for k in range(len(s))) if t == t[::-1]))
