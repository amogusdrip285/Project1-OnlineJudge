import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import prod

n = read(1)[0]
a = read(n)
print(*(prod(a[:i] + a[i + 1 :]) % 1000000006 for i in range(n)))
