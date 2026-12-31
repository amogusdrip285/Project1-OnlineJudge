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
way = {1: [1]}
todo = [1]
for x in todo:
    for y in near[x]:
        if y not in way:
            way[y] = [*way[x], y]
            todo.append(y)
coins = [0] * (n + 1)
for _ in range(q):
    kind, a = read(2)
    if kind == 1:
        b, v = read(2)
        meet = [x for x in way[a] if x in way[b]][-1]
        for x in {*way[a], *way[b]} - {*way[meet]} | {meet}:
            coins[x] += v
    else:
        print(sum(coins[x] for x in way if a in way[x]))
