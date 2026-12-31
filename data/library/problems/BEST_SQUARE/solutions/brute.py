import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
a = [read(m) for _ in range(n)]
print(
    max(
        sum(sum(row[x : x + k]) for row in a[y : y + k])
        for y in range(n - k + 1)
        for x in range(m - k + 1)
    )
)
