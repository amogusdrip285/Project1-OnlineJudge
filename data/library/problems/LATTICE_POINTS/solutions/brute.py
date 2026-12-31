import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import gcd

n = read(1)[0]
p = [read(2) for _ in range(n)]
sides = list(zip(p, p[1:] + p[:1]))
border = sum(gcd(a - c, b - d) for (a, b), (c, d) in sides)
xs, ys = zip(*p)
if max(xs) - min(xs) > 100:
    # Too large to look at every tree: cut the field into columns instead.
    twice = abs(sum((a - c) * (b + d) for (a, b), (c, d) in sides))
    print((twice + 2 - border) // 2, border)
else:
    inside = 0
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            on = odd = False
            for (a, b), (c, d) in sides:
                turn = (c - a) * (y - b) - (d - b) * (x - a)
                on |= (
                    turn == 0
                    and min(a, c) <= x <= max(a, c)
                    and min(b, d) <= y <= max(b, d)
                )
                if (b > y) != (d > y) and (turn > 0) == (d > b):
                    odd = not odd
            inside += odd and not on
    print(inside, border)
