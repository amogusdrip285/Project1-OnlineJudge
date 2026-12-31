import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from bisect import bisect_right

n, m, p = read(3)
a, b = read(n), sorted(read(m))
print(sum(bisect_right(b, p // x) for x in a))
