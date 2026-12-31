import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = read(n)
for _ in range(q):
    kind, i = read(2)
    if kind == 1:
        a[i - 1] = read(1)[0]
    else:
        i, jumps = i - 1, 0
        while i < n:
            i += a[i]
            jumps += 1
        print(jumps)
