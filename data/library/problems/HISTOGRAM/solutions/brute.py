import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
h = read(n)
print(max(min(h[i:j]) * (j - i) for i in range(n) for j in range(i + 1, n + 1)))
