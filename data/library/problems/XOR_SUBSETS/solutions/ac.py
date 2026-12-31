import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, x = read(2)
basis = []
for y in read(n):
    for b in basis:
        y = min(y, y ^ b)
    if y:
        basis.append(y)
for b in basis:
    x = min(x, x ^ b)
print(0 if x else 2 ** (n - len(basis)))
