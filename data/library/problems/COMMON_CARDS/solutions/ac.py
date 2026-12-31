import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

n, m = read(2)
both = sorted((Counter(read(n)) & Counter(read(m))).elements())
print(len(both))
print(*both)
