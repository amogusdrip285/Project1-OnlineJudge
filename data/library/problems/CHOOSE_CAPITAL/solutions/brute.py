import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = read(2)
    near[a].append((b, 0))
    near[b].append((a, 1))


def turns(x, before=0):
    return sum(wrong + turns(y, x) for y, wrong in near[x] if y != before)


count = [turns(x) for x in range(1, n + 1)]
print(min(count))
print(*(x for x in range(1, n + 1) if count[x - 1] == min(count)))
