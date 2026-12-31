import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from bisect import bisect_right

n, m, q = read(3)
a = sorted(read(n * m))
for limit in read(q):
    print(bisect_right(a, limit))
