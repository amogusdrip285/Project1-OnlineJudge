import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from bisect import bisect_left

n, q = read(2)
a = read(n)
for x in read(q):
    i = bisect_left(a, x)
    print("FOUND" if i < n and a[i] == x else "INSERT", i + 1)
