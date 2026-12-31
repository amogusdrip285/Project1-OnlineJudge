import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache


@cache
def wins(heaps):
    return any(not wins(after) for after in moves(heaps))


def moves(heaps):
    for i, size in enumerate(heaps):
        for left in range(size):
            yield tuple(sorted((*heaps[:i], left, *heaps[i + 1 :])))


print(sum(not wins(after) for after in moves(tuple(read(read(1)[0])))))
