import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
rows = data[2:]
steps = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
dist = {(i, j): 10**9 for i in range(n) for j in range(m)}
dist[0, 0] = 0
for _ in range(n * m):
    for (x, y), d in list(dist.items()):
        for name, (dx, dy) in steps.items():
            to = x + dx, y + dy
            if to in dist:
                dist[to] = min(dist[to], d + (rows[x][y] != name))
print(dist[n - 1, m - 1])
