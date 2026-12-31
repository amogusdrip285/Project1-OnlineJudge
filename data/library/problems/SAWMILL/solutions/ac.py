import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
a = sorted(read(n), reverse=True) + [0]
wood = 0
for i in range(n):
    layer = (i + 1) * (a[i] - a[i + 1])
    if wood + layer >= m:
        print(a[i] - -(-(m - wood) // (i + 1)))
        break
    wood += layer
