import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
print(
    max(
        sum(k * x for k, x in enumerate(a[i:j], 1))
        for i in range(n + 1)
        for j in range(i, n + 1)
    )
)
