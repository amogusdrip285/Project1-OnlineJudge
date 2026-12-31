import sys

s = sys.stdin.read().strip()
lengths = [k for k in range(1, len(s)) if s[:k] == s[-k:]]
print(len(lengths))
print(*lengths)
