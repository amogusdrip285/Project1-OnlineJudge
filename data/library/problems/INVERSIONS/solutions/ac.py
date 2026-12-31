# Fenwick tree over the ranks of the values.
import sys

a = list(map(int, sys.stdin.read().split()[1:]))
rank = {value: i for i, value in enumerate(sorted(set(a)), 1)}
size = len(rank)
tree = [0] * (size + 1)
total = 0
for seen, value in enumerate(a):
    r = i = rank[value]
    not_larger = 0
    while i:
        not_larger += tree[i]
        i &= i - 1
    total += seen - not_larger
    while r <= size:
        tree[r] += 1
        r += r & -r
print(total)
