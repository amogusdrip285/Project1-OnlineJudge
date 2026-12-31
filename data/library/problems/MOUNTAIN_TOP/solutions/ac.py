import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, a, b = read(3)
top = (a + b) // 2
print(max(1, min(n, top)))
