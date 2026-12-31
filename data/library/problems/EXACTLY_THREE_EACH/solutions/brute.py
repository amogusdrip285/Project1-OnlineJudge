import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
print(
    sum(
        all(a[i:j].count(x) == 3 for x in a[i:j])
        for i in range(n)
        for j in range(i + 3, n + 1, 3)
    )
)
