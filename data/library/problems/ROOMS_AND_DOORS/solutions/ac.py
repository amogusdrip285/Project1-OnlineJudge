import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

n, m = read(2)
boss = list(range(n + 1))


def find(x):
    while boss[x] != x:
        boss[x] = x = boss[boss[x]]
    return x


for _ in range(m):
    a, b = read(2)
    boss[find(a)] = find(b)
sizes = Counter(find(x) for x in range(1, n + 1))
print(len(sizes), max(sizes.values()))
