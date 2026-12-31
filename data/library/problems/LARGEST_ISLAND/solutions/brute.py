import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
group = {(i, j): (i, j) for i in range(n) for j in range(m) if data[2 + i][j] == "#"}
changed = True
while changed:
    changed = False
    for (i, j), name in list(group.items()):
        for near in ((i, j + 1), (i + 1, j), (i, j - 1), (i - 1, j)):
            if near in group and group[near] < group[i, j]:
                group[i, j] = group[near]
                changed = True
names = list(group.values())
print(max(map(names.count, names), default=0))
