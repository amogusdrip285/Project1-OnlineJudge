import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

n, m, k = read(3)
alive = {(i, j) for i in range(n) for j in range(m) if data[3 + i][j] == "#"}
for _ in range(k):
    near = Counter(
        (i + a, j + b)
        for i, j in alive
        for a in (-1, 0, 1)
        for b in (-1, 0, 1)
        if a or b
    )
    alive = {
        (i, j)
        for (i, j), count in near.items()
        if 0 <= i < n
        and 0 <= j < m
        and (count == 3 or (count == 2 and (i, j) in alive))
    }
for i in range(n):
    print("".join("#" if (i, j) in alive else "." for j in range(m)))
