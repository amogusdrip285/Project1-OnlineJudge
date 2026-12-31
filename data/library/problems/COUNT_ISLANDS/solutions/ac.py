# Joins cells with a disjoint set union.
import sys

rows = sys.stdin.read().split()
n, m = int(rows[0]), int(rows[1])
cells = "".join(rows[2:])
parent = list(range(n * m))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


islands = 0
for i, c in enumerate(cells):
    if c != "#":
        continue
    islands += 1
    for other, near in ((i - 1, i % m > 0), (i - m, i >= m)):
        if near and cells[other] == "#":
            a, b = find(i), find(other)
            if a != b:
                parent[a] = b
                islands -= 1
print(islands)
