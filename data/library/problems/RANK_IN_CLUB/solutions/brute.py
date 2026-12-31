import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
strength = [0, *read(n)]
club = list(range(n + 1))
for _ in range(q):
    kind, a, b = read(3)
    if kind == 1:
        old, new = club[a], club[b]
        club = [new if c == old else c for c in club]
    else:
        group = sorted(
            (x for x in range(1, n + 1) if club[x] == club[a]),
            key=lambda x: -strength[x],
        )
        print(group[b - 1] if b <= len(group) else -1)
