import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = [0] * n
for _ in range(q):
    kind, left, right = read(3)
    if kind == 1:
        a[left - 1 : right] = read(1) * (right - left + 1)
    else:
        print(max(a[left - 1 : right]))
