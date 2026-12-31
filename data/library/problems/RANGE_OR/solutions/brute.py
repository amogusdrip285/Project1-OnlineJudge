import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import reduce
from operator import and_, or_

n, q = read(2)
a = read(n)
for _ in range(q):
    left, right = read(2)
    part = a[left - 1 : right]
    print(reduce(or_, part), reduce(and_, part))
