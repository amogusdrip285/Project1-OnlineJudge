import sys

lines = sys.stdin.read().split("\n")
n, q = map(int, lines[0].split())
parent = [0, 0, *map(int, lines[1].split())]
on = [0, *map(int, lines[2])]


def below(x, top):
    return x == top or (x and below(parent[x], top))


for line in lines[3 : q + 3]:
    kind, x = map(int, line.split())
    part = [y for y in range(1, n + 1) if below(y, x)]
    if kind == 1:
        for y in part:
            on[y] ^= 1
    else:
        print(sum(on[y] for y in part))
