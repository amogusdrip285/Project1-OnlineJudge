import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

n, m = read(2)


def fill(covered, i=0, after=0):
    """All ways to complete a column; yields the cells covered in the next one."""
    if i == n:
        yield after
    elif covered >> i & 1:
        yield from fill(covered, i + 1, after)
    else:
        yield from fill(covered, i + 1, after | 1 << i)
        if i + 1 < n and not covered >> i + 1 & 1:
            yield from fill(covered, i + 2, after)


ways = Counter({0: 1})
for _ in range(m):
    following = Counter()
    for covered, count in ways.items():
        for after in fill(covered):
            following[after] += count
    ways = following
print(ways[0] % (10**9 + 7))
