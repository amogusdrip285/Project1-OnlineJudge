# The largest flow equals the smallest cut: try every way to split the stations.
n, m = map(int, input().split())
pipes = [tuple(map(int, input().split())) for _ in range(m)]
best = None
for side in range(1 << (n - 2)):
    left = 1 | side << 1  # bit i is station i + 1; station n is never on this side
    cut = sum(c for a, b, c in pipes if left >> (a - 1) & 1 and not left >> (b - 1) & 1)
    if best is None or cut < best:
        best = cut
print(best)
