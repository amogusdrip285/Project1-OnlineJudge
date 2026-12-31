import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
colour = [0, *read(n)]
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = read(2)
    near[a].append(b)
    near[b].append(a)


def walk(x, before):
    found = [colour[x]]
    for y in near[x]:
        if y != before:
            found += walk(y, x)
    most = max(map(found.count, found))
    answers[x] = sum(c for c in set(found) if found.count(c) == most)
    return found


answers = [0] * (n + 1)
walk(1, 0)
print(*answers[1:])
