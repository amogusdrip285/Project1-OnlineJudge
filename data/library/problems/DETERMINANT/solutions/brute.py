import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations
from math import prod

n = read(1)[0]
a = [read(n) for _ in range(n)]
total = 0
for p in permutations(range(n)):
    swaps = sum(p[i] > p[j] for j in range(n) for i in range(j))
    total += (-1) ** swaps * prod(a[i][p[i]] for i in range(n))
print(total % 998244353)
