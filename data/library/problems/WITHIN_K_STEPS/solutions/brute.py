import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = read(2)
    near[a].append(b)
    near[b].append(a)


def reach(x, steps, before=0):
    return (
        1 + sum(reach(y, steps - 1, x) for y in near[x] if y != before)
        if steps >= 0
        else 0
    )


for x in range(1, n + 1):
    print(reach(x, k))
