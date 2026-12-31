import sys

n, m, *rows, word = sys.stdin.read().split()
cells = {(y, x): c for y, row in enumerate(rows) for x, c in enumerate(row)}
paths = [[p] for p in cells if cells[p] == word[0]]
for letter in word[1:]:
    longer = []
    for path in paths:
        y, x = path[-1]
        for p in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if cells.get(p) == letter and p not in path:
                longer.append([*path, p])
    paths = longer
print(len(paths))
