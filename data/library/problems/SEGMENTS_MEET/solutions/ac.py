import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from fractions import Fraction


def meet(x1, y1, x2, y2, x3, y3, x4, y4):
    ax, ay, bx, by, cx, cy = x2 - x1, y2 - y1, x4 - x3, y4 - y3, x3 - x1, y3 - y1
    det = ax * by - ay * bx
    if det:  # point 1 + s * a = point 3 + t * b
        s, t = Fraction(cx * by - cy * bx, det), Fraction(cx * ay - cy * ax, det)
        return 0 <= s <= 1 and 0 <= t <= 1
    if ax * cy - ay * cx:
        return False
    first, second = sorted([(x1, y1), (x2, y2)]), sorted([(x3, y3), (x4, y4)])
    return max(first[0], second[0]) <= min(first[1], second[1])


for _ in range(read(1)[0]):
    print("YES" if meet(*read(8)) else "NO")
