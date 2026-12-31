import sys

n, *a = map(int, sys.stdin.read().split())
print(sum(a[i] > 2 * a[j] for j in range(n) for i in range(j)))
