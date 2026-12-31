import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
to = [0, *read(n)]
for _ in range(q):
    x, k = read(2)
    path = []
    while x not in path:
        path.append(x)
        x = to[x]
    start = path.index(x)
    print(path[k] if k < len(path) else path[start + (k - start) % (len(path) - start)])
