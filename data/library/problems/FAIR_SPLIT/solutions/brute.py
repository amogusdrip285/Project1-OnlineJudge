import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
sums = {0}
for x in a:
    sums |= {s + x for s in sums}
print(min(abs(sum(a) - 2 * s) for s in sums))
