import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from bisect import bisect_left, insort

n, q = read(2)
free = list(range(1, n + 1))
for _ in range(q):
    kind, x = read(2)
    if kind == 1:
        print(free.pop(x - 1) if x <= len(free) else -1)
    else:
        i = bisect_left(free, x)
        if i == len(free) or free[i] != x:
            insort(free, x)
