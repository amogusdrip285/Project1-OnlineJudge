from itertools import combinations

input()
print(sum(a ^ b for a, b in combinations(map(int, input().split()), 2)))
