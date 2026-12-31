import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = read(2)
    near[a].append(b)
    near[b].append(a)


def route(a, b, before=0):
    if a == b:
        return [a]
    for x in near[a]:
        if x != before and (rest := route(x, b, a)):
            return [a, *rest]
    return []


for _ in range(q):
    a, b, k = read(3)
    way = route(a, b)
    print(way[k - 1] if k <= len(way) else -1)
