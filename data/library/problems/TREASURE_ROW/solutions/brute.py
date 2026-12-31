import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
print(
    max(
        sum(a[i] for i in range(n) if m >> i & 1)
        for m in range(1 << n)
        if not m & m >> 1
    )
)
