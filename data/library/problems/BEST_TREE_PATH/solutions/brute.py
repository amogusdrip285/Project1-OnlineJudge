import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
value = [0, *read(n)]
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = read(2)
    near[a].append(b)
    near[b].append(a)


def best(x, before):
    return value[x] + max([0] + [best(y, x) for y in near[x] if y != before])


print(max(best(x, 0) for x in range(1, n + 1)))
