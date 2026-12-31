import itertools
import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b = read(2)
good = 0
for x in range(a, b + 1):
    s = str(x)
    good += all(p != q for p, q in itertools.pairwise(s))
print(good)
