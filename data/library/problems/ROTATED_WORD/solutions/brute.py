import sys

a, b = sys.stdin.read().split()
print(next((k for k in range(len(a)) if a[k:] + a[:k] == b), -1))
