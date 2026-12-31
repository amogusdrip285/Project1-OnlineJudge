import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
sums = {0}
for x in read(n):
    sums |= {(s + x) % m for s in sums}
print(max(sums))
