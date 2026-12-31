import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
parent = [0, 0, *read(n - 1)]


def ancestor(x, k):
    for _ in range(k):
        x = parent[x]
    return x


for _ in range(q):
    x, k = read(2)
    a = ancestor(x, k)
    print(sum(ancestor(y, k) == a for y in range(1, n + 1)) - 1 if a else 0)
