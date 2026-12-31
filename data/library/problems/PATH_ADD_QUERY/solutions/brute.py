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
value = [0] * (n + 1)


def path(a, b, before=0):
    if a == b:
        return [a]
    for y in near[a]:
        if y != before:
            rest = path(y, b, a)
            if rest:
                return [a, *rest]
    return []


for _ in range(q):
    kind, a, b = read(3)
    if kind == 1:
        v = read(1)[0]
        for x in path(a, b):
            value[x] += v
    else:
        print(sum(value[x] for x in path(a, b)))
