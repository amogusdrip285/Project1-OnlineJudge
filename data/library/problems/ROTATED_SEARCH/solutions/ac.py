import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
where = {x: i for i, x in enumerate(read(n), 1)}
print("\n".join(str(where.get(x, -1)) for x in read(q)))
