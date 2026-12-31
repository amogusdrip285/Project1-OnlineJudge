import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
points = [read(2) for _ in range(n)]
for _ in range(q):
    x1, y1, x2, y2 = read(4)
    print(sum(x1 <= x <= x2 and y1 <= y <= y2 for x, y in points))
