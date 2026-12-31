import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = read(n)
print(
    max(
        j - i
        for i in range(n + 1)
        for j in range(i, n + 1)
        if sum(a[i:j]) >= k * (j - i)
    )
)
