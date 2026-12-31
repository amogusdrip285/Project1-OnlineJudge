import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
for y in range(n):
    row = "".join("#."[(x + y) % 2] * k for x in range(m))
    print("\n".join([row] * k))
