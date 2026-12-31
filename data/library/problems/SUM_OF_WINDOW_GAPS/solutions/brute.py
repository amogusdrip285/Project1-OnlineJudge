import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = read(n)
print(sum(max(a[i : i + k]) - min(a[i : i + k]) for i in range(n - k + 1)))
