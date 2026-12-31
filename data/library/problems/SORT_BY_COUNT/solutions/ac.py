import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

a = read(read(1)[0])
count = Counter(a)
print(*sorted(a, key=lambda x: (-count[x], x)))
