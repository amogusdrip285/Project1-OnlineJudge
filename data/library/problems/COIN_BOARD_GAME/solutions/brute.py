import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
a = [read(m) for _ in range(n)]


def play(i, j, first, points):
    if (i, j) == (n - 1, m - 1):
        return points
    results = [
        play(x, y, not first, points + (a[x][y] if first else -a[x][y]))
        for x, y in ((i + 1, j), (i, j + 1))
        if x < n and y < m
    ]
    return max(results) if first else min(results)


print(play(0, 0, True, 0))
