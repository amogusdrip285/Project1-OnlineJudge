import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import gcd

n, q = read(2)
a = read(n)
for _ in range(q):
    left, right = read(2)
    print(gcd(*a[left - 1 : right]))
