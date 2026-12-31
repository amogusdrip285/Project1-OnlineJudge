import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, a, b = read(3)
x = read(n)
print(sum(a <= sum(x[i:j]) <= b for i in range(n) for j in range(i + 1, n + 1)))
