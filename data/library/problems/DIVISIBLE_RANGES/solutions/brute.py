import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
a = read(n)
print(sum(sum(a[i:j]) % m == 0 for i in range(n) for j in range(i + 1, n + 1)))
