import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
a = [[0] * m for _ in range(n)]
for _ in range(k):
    y1, x1, y2, x2 = read(4)
    for y in range(y1 - 1, y2):
        for x in range(x1 - 1, x2):
            a[y][x] += 1
print(sum(row.count(0) for row in a), max(map(max, a)))
