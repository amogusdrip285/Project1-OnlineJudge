import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
coats = [0] * n
for _ in range(m):
    left, right = read(2)
    for i in range(left - 1, right):
        coats[i] += 1
print(coats.count(k))
