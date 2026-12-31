import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import atan2, tau

n, q = read(2)
corners = [read(2) for _ in range(n)]
for _ in range(q):
    x, y = read(2)
    angle = 0
    border = False
    for (a, b), (c, d) in zip(corners, corners[1:] + corners[:1]):
        a, b, c, d = a - x, b - y, c - x, d - y
        cross, dot = a * d - b * c, a * c + b * d
        if cross == 0 and dot <= 0:
            border = True
        angle += atan2(cross, dot)
    print("BORDER" if border else "INSIDE" if abs(angle) > tau / 2 else "OUTSIDE")
