import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
first, last = {}, {}
for i, x in enumerate(read(n), 1):
    first.setdefault(x, i)
    last[x] = i
print("\n".join(f"{first.get(x, -1)} {last.get(x, -1)}" for x in read(q)))
