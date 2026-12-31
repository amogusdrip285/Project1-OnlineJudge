import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = read(2)
    near[a].append(b)
    near[b].append(a)
far = {}
for start in range(1, n + 1):
    dist, todo = {start: 0}, [start]
    for x in todo:
        for y in near[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                todo.append(y)
    far[start] = dist[todo[-1]]
best = [x for x in far if far[x] == min(far.values())]
print(len(best), min(far.values()))
print(*best)
