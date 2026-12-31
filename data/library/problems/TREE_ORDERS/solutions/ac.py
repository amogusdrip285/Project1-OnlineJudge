import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
child = [[0, 0]] + [read(2) for _ in range(n)]
orders = [], [], []
stack = [(1, 0)]
while stack:
    x, stage = stack.pop()
    if x == 0:
        continue
    orders[stage].append(x)
    if stage < 2:
        stack += [(x, stage + 1), (child[x][stage], 0)]
for order in orders:
    print(*order)
