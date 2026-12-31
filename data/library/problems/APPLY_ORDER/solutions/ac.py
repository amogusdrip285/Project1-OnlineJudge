import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
p = read(n)
print(*(i + 1 for i in sorted(range(n), key=p.__getitem__)))
print(sum(x == i for i, x in enumerate(p, 1)))
