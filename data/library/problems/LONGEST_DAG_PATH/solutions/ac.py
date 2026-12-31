# Longest run that starts at each point, by depth-first search with an own stack.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
slopes = [[] for _ in range(n + 1)]
for a, b, c in zip(data[2::3], data[3::3], data[4::3]):
    slopes[a].append((b, c))
run = [None] * (n + 1)
for start in range(1, n + 1):
    stack = [start]
    while stack:
        a = stack[-1]
        missing = [b for b, _ in slopes[a] if run[b] is None] if run[a] is None else []
        if missing:
            stack += missing
        else:
            stack.pop()
            if run[a] is None:
                run[a] = max((run[b] + c for b, c in slopes[a]), default=0)
print(max(run[1:]))
