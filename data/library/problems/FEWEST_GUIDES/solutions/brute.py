import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
pairs = {tuple(read(2)) for _ in range(m)}


def guides(left):
    if not left:
        return 0
    first, rest = left[0], left[1:]
    best = n
    # Give the first tour to a guide together with any chain of the others.
    for mask in range(1 << len(rest)):
        group = [first] + [x for i, x in enumerate(rest) if mask >> i & 1]
        if chain(group):
            best = min(
                best, 1 + guides([x for i, x in enumerate(rest) if not mask >> i & 1])
            )
    return best


def chain(group):
    order = []
    left = set(group)
    while left:
        free = [x for x in left if not any((y, x) in pairs for y in left)]
        if len(free) != 1 or (order and (order[-1], free[0]) not in pairs):
            return False
        order.append(free[0])
        left.remove(free[0])
    return True


print(guides(list(range(1, n + 1))))
