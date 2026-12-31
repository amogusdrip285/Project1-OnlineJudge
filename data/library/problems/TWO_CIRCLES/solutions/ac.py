import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import isqrt

for _ in range(read(1)[0]):
    x, y, r, u, v, s = read(6)
    d = (x - u) ** 2 + (y - v) ** 2
    root = isqrt(d)
    exact = root * root == d
    if d == 0:
        print(-1 if r == s else 0)
    elif exact:
        # A triangle with the sides r, s and root
        a, b, c = sorted((r, s, root))
        print(2 if a + b > c else int(a + b == c))
    else:
        print(2 if abs(r - s) <= root < r + s else 0)
