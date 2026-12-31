import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
parent = [0, 0, *read(n - 1)]
water = [0] * (n + 1)
for _ in range(q):
    kind, x = read(2)
    if kind == 1:
        water[x] += read(1)[0]
    else:
        total = 0
        while x:
            total += water[x]
            x = parent[x]
        print(total)
