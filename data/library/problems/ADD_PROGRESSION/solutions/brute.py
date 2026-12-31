import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
a = [0] * n
for _ in range(m):
    left, right, x = read(3)
    for i in range(left - 1, right):
        a[i] += (i - left + 2) * x
print(*a)
