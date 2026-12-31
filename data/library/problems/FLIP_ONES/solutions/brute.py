import sys

n, k, s = sys.stdin.read().split()
n, k = int(n), int(k)
print(
    max(j - i for i in range(n + 1) for j in range(i, n + 1) if s[i:j].count("0") <= k)
)
