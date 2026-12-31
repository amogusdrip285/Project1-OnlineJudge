import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
parent = [0, 0, *read(n - 1)]
depth = {0: -1}
for x in range(1, n + 1):
    way = []
    while x not in depth:
        way.append(x)
        x = parent[x]
    d = depth[x]
    for y in reversed(way):
        d += 1
        depth[y] = d
print(n - len(set(parent[2:])), max(depth.values()))
