# Wrong: only compares neighbours after sorting by x.
import itertools

points = sorted(tuple(map(int, input().split())) for _ in range(int(input())))
print(min((a - c) ** 2 + (b - d) ** 2 for (a, b), (c, d) in itertools.pairwise(points)))
