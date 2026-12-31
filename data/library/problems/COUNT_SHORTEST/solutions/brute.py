import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
roads = [read(3) for _ in range(m)]
# ways[x][d]: routes of length d to x; the shortest route has at most n - 1 roads.
found = {}
now = {(1, 0): 1}
for _ in range(n):
    for (x, d), count in now.items():
        if x == n:
            found[d] = found.get(d, 0) + count
    after = {}
    for (x, d), count in now.items():
        for a, b, w in roads:
            if a == x:
                after[b, d + w] = after.get((b, d + w), 0) + count
    now = after
print(f"{min(found)} {found[min(found)] % (10**9 + 7)}" if found else -1)
