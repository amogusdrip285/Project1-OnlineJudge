import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
boss = [0, 0, *read(n - 1)]
given = [0] * (n + 1)
for _ in range(q):
    kind, x = read(2)
    if kind == 1:
        given[x] += read(1)[0]
    else:
        total = 0
        while x:
            total += given[x]
            x = boss[x]
        print(total)
