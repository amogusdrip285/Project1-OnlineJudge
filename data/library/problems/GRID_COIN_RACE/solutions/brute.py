import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
a = [read(m) for _ in range(n)]


def play(y, x, first, second):
    # Points of both players at the end; the player to move is `first`.
    ends = [
        play(v, u, second, first + a[v][u])[::-1]
        for v, u in ((y + 1, x), (y, x + 1))
        if v < n and u < m
    ]
    return max(ends, key=lambda end: end[0] - end[1]) if ends else (first, second)


first, second = play(0, 0, 0, 0)
print(first - second)
