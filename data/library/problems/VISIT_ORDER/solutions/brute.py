import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
parent = [0, 0, *read(n - 1)]


def tour(x):
    return [x, *(z for y in range(2, n + 1) if parent[y] == x for z in tour(y))]


for _ in range(q):
    x, k = read(2)
    rooms = tour(x)
    print(rooms[k - 1] if k <= len(rooms) else -1)
