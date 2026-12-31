import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache


@cache
def wins(heaps):
    for i, size in enumerate(heaps):
        rest = heaps[:i] + heaps[i + 1 :]
        for a in range(1, (size + 1) // 2):
            if not wins(tuple(sorted((*rest, a, size - a)))):
                return True
    return False


for _ in range(read(1)[0]):
    print("FIRST" if wins(tuple(sorted(read(read(1)[0])))) else "SECOND")
