import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache

s = read(read(1)[0])


@cache
def wins(heaps):
    return any(
        not wins(tuple(sorted((*heaps[:i], h - x, *heaps[i + 1 :]))))
        for i, h in enumerate(heaps)
        for x in s
        if x <= h
    )


for _ in range(read(1)[0]):
    print("FIRST" if wins(tuple(sorted(read(read(1)[0])))) else "SECOND")
