import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
edges = [read(2) for _ in range(n - 1)]


def orders(built):
    if len(built) == n:
        return 1
    after = {b for e in edges for a, b in (e, e[::-1]) if a in built and b not in built}
    return sum(orders(built | {x}) for x in after)


for x in range(1, n + 1):
    print(orders({x}) % 1000000007)
