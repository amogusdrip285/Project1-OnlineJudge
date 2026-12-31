import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


# The losing squares form a chain: the k-th one has the smallest unused number and its double step k.
losing, used, a = set(), set(), 0
for k in range(1001):
    while a in used:
        a += 1
    used |= {a, a + k}
    losing |= {(a, a + k), (a + k, a)}
for _ in range(read(1)[0]):
    print("SECOND" if tuple(read(2)) in losing else "FIRST")
