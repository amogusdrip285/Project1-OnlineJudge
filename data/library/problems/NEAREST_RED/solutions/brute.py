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
red = {1}
for _ in range(q):
    kind, x = read(2)
    if kind == 1:
        red.add(x)
        continue
    seen, steps = {x}, 0
    while not seen & red:
        seen |= {y for x in seen for y in near[x]}
        steps += 1
    print(steps)
