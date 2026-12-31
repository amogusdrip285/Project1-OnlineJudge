import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = read(n)
for _ in range(q):
    kind, x, y = read(3)
    if kind == 1:
        a[x - 1] = y
    else:
        part = a[x - 1 : y]
        print(sum(part[::2]) - sum(part[1::2]))
