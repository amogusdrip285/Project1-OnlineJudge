import sys

s = sys.stdin.read().strip()
n = len(s)
print(
    next(
        (
            s[i : i + k]
            for k in range(n - 1, 0, -1)
            for i in range(n - k)
            if s.find(s[i : i + k], i + 1) >= 0
        ),
        -1,
    )
)
