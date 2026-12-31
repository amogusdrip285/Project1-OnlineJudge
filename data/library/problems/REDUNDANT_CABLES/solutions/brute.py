import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
group = list(range(n + 1))
useless = []
for i in range(1, m + 1):
    a, b = read(2)
    old, new = group[a], group[b]
    if old == new:
        useless.append(i)
    group = [new if g == old else g for g in group]
print(len(useless), len(set(group[1:])))
print(*useless)
