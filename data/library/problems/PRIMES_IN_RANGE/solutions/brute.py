import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b = read(2)
print(
    sum(
        x > 1 and all(x % p for p in range(2, int(x**0.5) + 1)) for x in range(a, b + 1)
    )
)
