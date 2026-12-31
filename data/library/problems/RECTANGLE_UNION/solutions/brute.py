import itertools

n = int(input())
posters = [tuple(map(int, input().split())) for _ in range(n)]
xs = sorted({x for p in posters for x in (p[0], p[2])})
ys = sorted({y for p in posters for y in (p[1], p[3])})
area = 0
for x, xx in itertools.pairwise(xs):
    for y, yy in itertools.pairwise(ys):
        if any(a <= x and xx <= c and b <= y and yy <= d for a, b, c, d in posters):
            area += (xx - x) * (yy - y)
print(area)
