# Disjoint sets: a joins the people that b can't be with, and the other way round.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
parent = list(range(2 * n + 2))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


possible = True
for a, b in zip(data[2::2], data[3::2]):
    if find(a) == find(b):
        possible = False
        break
    parent[find(a)] = find(b + n)
    parent[find(b)] = find(a + n)
print("YES" if possible else "NO")
