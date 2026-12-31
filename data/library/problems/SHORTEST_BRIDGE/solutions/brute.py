import sys

n, m, *rows = sys.stdin.read().split()
land = {(y, x) for y, row in enumerate(rows) for x, c in enumerate(row) if c == "#"}
first = [land.pop()]
for y, x in first:
    for p in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
        if p in land:
            land.remove(p)
            first.append(p)
print(min(abs(y - v) + abs(x - u) for y, x in first for v, u in land) - 1)
