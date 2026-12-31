import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter
from math import gcd

n, q = read(2)
a = read(n)
total = Counter()
for i in range(n):
    g = 0
    for x in a[i:]:
        g = gcd(g, x)
        total[g] += 1
for d in read(q):
    print(total[d])
