import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
print(sum(min(max(a[: i + 1]), max(a[i:])) - a[i] for i in range(n)))
