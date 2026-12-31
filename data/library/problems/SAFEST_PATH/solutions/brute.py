import sys

n, m, *rows = sys.stdin.read().split()
n, m = int(n), int(m)
cells = {(y, x) for y in range(n) for x in range(m)}
thieves = [p for p in cells if rows[p[0]][p[1]] == "T"]
near = {(y, x): min(abs(y - v) + abs(x - u) for v, u in thieves) for y, x in cells}
for safety in range(n + m, -1, -1):
    left = {p for p in cells if near[p] >= safety}
    if (0, 0) not in left:
        continue
    todo = [(0, 0)]
    for y, x in todo:
        for p in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if p in left:
                left.remove(p)
                todo.append(p)
    if (n - 1, m - 1) in todo:
        print(safety)
        break
