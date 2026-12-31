# Every person knows their group; the smaller group moves into the larger one.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
group = [[i] for i in range(n + 1)]
groups, largest = n, 1
out = []
for a, b in zip(data[2::2], data[3::2]):
    big, small = group[a], group[b]
    if big is not small:
        if len(big) < len(small):
            big, small = small, big
        big += small
        for person in small:
            group[person] = big
        groups -= 1
        largest = max(largest, len(big))
    out.append(f"{groups} {largest}")
print("\n".join(out))
