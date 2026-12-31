import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
a = read(n)
for x in read(q):
    print(min(a, key=lambda y: (abs(x - y), y)))
