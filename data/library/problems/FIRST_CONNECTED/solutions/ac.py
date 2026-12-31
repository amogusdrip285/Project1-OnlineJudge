# Join the smaller tree to the larger one and remember when; no path compression, so the time of
# connection is the largest one on the short way between the two towns.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, q = data[:3]
NEVER = m + 1
parent = list(range(n + 1))
size = [1] * (n + 1)
joined = [NEVER] * (n + 1)
for time in range(1, m + 1):
    a, b = data[2 * time + 1], data[2 * time + 2]
    while parent[a] != a:
        a = parent[a]
    while parent[b] != b:
        b = parent[b]
    if a != b:
        if size[a] > size[b]:
            a, b = b, a
        parent[a] = b
        size[b] += size[a]
        joined[a] = time
out = []
for a, b in zip(data[3 + 2 * m :: 2], data[4 + 2 * m :: 2]):
    time = 0
    while a != b and time < NEVER:
        if joined[a] > joined[b]:
            a, b = b, a
        time = joined[a]
        a = parent[a]
    out.append(-1 if time == NEVER else time)
print("\n".join(map(str, out)))
