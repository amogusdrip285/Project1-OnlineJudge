import sys

s = sys.stdin.read().strip()
n = len(s)
print(
    max(
        j - i
        for i in range(n)
        for j in range(i, n + 1)
        if 2 * s[i:j].count("B") == j - i
    )
)
