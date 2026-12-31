import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, d = read(2)
a = read(n)
print(
    max(
        j - i
        for i in range(n)
        for j in range(i + 1, n + 1)
        if max(a[i:j]) - min(a[i:j]) <= d
    )
)
