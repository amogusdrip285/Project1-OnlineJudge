import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = read(n)
for _ in range(q):
    left, right = read(2)
    part = a[left - 1 : right]
    print(left + part.index(max(part)))
