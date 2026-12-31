import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, left, right = read(3)
a = read(n)
print(*a[: left - 1], *reversed(a[left - 1 : right]), *a[right:])
