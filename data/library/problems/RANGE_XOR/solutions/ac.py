import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import accumulate
from operator import xor

n, q = read(2)
p = [0, *accumulate(read(n), xor)]
for _ in range(q):
    left, right = read(2)
    print(p[right] ^ p[left - 1])
