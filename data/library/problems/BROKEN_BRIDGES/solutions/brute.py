import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
bridges = [read(2) for _ in range(m)]
for i in range(m):
    group = list(range(n + 1))
    for a, b in bridges[i + 1 :]:
        old, new = group[a], group[b]
        group = [new if g == old else g for g in group]
    print(len(set(group[1:])))
