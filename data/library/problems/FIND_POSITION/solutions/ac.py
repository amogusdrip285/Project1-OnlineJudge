import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, x = read(2)
a = read(n)
if x in a:
    print(a.index(x) + 1, n - a[::-1].index(x))
else:
    print(-1)
