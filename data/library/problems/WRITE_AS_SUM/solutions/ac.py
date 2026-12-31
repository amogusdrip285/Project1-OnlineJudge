import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
found = {0: [()]}
for total in range(1, n + 1):
    found[total] = [
        (first, *rest)
        for first in range(1, total + 1)
        for rest in found[total - first]
        if not rest or rest[0] <= first
    ]
for parts in sorted(found[n], reverse=True):
    print(*parts)
