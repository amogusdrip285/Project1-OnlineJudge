import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, q = data[:3]
prefix = [[0] * (m + 1)]
at = 3
for _ in range(n):
    row, total = [0], 0
    for x, above in zip(data[at : at + m], prefix[-1][1:]):
        total += x
        row.append(total + above)
    prefix.append(row)
    at += m
out = []
for i in range(at, at + 4 * q, 4):
    r1, c1, r2, c2 = data[i : i + 4]
    top, bottom = prefix[r1 - 1], prefix[r2]
    out.append(bottom[c2] - bottom[c1 - 1] - top[c2] + top[c1 - 1])
print("\n".join(map(str, out)))
