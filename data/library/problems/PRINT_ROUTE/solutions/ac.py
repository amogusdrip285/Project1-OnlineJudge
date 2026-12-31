import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from heapq import heappop, heappush

n, m = read(2)
near = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, w = read(3)
    near[a].append((b, w))
    near[b].append((a, w))
# The whole route is part of the key, so the heap gives the required one first.
todo, done = [(0, 1, (1,))], set()
while todo:
    d, roads, route = heappop(todo)
    x = route[-1]
    if x == n:
        print(d)
        print(*route)
        break
    if x in done:
        continue
    done.add(x)
    for y, w in near[x]:
        if y not in done:
            heappush(todo, (d + w, roads + 1, (*route, y)))
else:
    print(-1)
