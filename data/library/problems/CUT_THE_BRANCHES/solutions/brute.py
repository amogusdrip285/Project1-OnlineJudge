import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache

n = read(1)[0]
parent = dict(enumerate(read(n - 1), 2))


def cut(left, x):
    gone = {x}
    for _ in left:
        gone |= {y for y in left if parent[y] in gone}
    return left - gone


@cache
def wins(left):
    return any(not wins(cut(left, x)) for x in left)


whole = frozenset(parent)
if wins(whole):
    print("FIRST")
    print(sum(not wins(cut(whole, x)) for x in whole))
else:
    print("SECOND")
