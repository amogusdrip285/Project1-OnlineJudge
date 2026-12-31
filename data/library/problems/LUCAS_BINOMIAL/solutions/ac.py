import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache
from math import comb

p, t = read(2)
f = [1]
for i in range(1, p):
    f.append(f[-1] * i % p)


@cache
def small(n, k):
    return f[n] * pow(f[k] * f[n - k], -1, p) % p


for _ in range(t):
    n, k = read(2)
    if n <= 1000:
        print(comb(n, k) % p)
        continue
    ways = 1
    while n and ways:
        ways = 0 if k % p > n % p else ways * small(n % p, k % p) % p
        n, k = n // p, k // p
    print(ways)
