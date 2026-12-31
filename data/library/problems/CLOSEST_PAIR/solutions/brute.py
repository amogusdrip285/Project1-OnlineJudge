from itertools import combinations

points = [tuple(map(int, input().split())) for _ in range(int(input()))]
print(min((a - c) ** 2 + (b - d) ** 2 for (a, b), (c, d) in combinations(points, 2)))
