import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = read(n)
print(max(sum(a[i:j]) for i in range(n) for j in range(i + 1, min(n, i + k) + 1)))
