import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
money = [0, *read(n)]
parent = [0, 0, *read(n - 1)]


def below(x, top):
    return x == top or (x and below(parent[x], top))


for _ in range(q):
    kind, x = read(2)
    if kind == 1:
        money[x] = read(1)[0]
    else:
        print(max(money[y] for y in range(1, n + 1) if below(y, x)))
