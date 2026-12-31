import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, m = read(2)
roads = [read(2) for _ in range(m)]
count = 0
for chosen in combinations(roads, n - 1):
    group = list(range(n + 1))
    for a, b in chosen:
        old, new = group[a], group[b]
        group = [new if g == old else g for g in group]
    count += len(set(group[1:])) == 1
print(count % 1000000007)
