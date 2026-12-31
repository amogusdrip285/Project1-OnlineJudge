import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache


@cache
def wins(stairs):
    for i, coins in enumerate(stairs):
        for k in range(1, coins + 1):
            after = [*stairs]
            after[i] -= k
            if i:
                after[i - 1] += k
            if not wins(tuple(after)):
                return True
    return False


for _ in range(read(1)[0]):
    print("FIRST" if wins(tuple(read(read(1)[0]))) else "SECOND")
