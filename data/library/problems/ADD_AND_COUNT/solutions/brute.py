import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = read(n)
for _ in range(q):
    kind, left, right, x = read(4)
    if kind == 1:
        for i in range(left - 1, right):
            a[i] += x
    else:
        print(a[left - 1 : right].count(x))
