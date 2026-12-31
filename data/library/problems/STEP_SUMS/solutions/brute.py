import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = read(n)
for _ in range(q):
    s, k = read(2)
    print(sum(a[s - 1 :: k]))
