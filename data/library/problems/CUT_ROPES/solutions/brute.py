import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = read(n)
print(
    max(
        (size for size in range(1, max(a) + 1) if sum(x // size for x in a) >= k),
        default=0,
    )
)
