import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b, w = read(3)
    near[a].append((b, w))
    near[b].append((a, w))
best = n
for start in range(1, n + 1):
    todo = [(start, 0, 0, 0)]
    for x, before, d, roads in todo:
        if d == k and roads:
            best = min(best, roads)
        todo += [(y, x, d + w, roads + 1) for y, w in near[x] if y != before]
print(best if best < n else -1)
