import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, t = read(2)
sums = {0}
for x in read(n):
    sums |= {s + x for s in sums}
print(min(abs(s - t) for s in sums))
