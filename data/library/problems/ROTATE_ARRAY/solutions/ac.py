import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = data[2:]
k %= n
print(*a[n - k :], *a[: n - k])
