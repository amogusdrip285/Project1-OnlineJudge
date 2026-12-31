import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b, w = read(3)
    near[a].append((b, w))
    near[b].append((a, w))
for _ in range(q):
    a, b = read(2)
    worst = {a: 0}
    todo = [a]
    for x in todo:
        for y, w in near[x]:
            if y not in worst:
                worst[y] = max(worst[x], w)
                todo.append(y)
    print(worst[b])
