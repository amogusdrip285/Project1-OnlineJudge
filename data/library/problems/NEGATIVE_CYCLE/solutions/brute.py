import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
far = 10**18
d = [[far] * n for _ in range(n)]
for _ in range(m):
    a, b, w = read(3)
    d[a - 1][b - 1] = min(d[a - 1][b - 1], w)
for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] < far and d[k][j] < far:
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
print("YES" if any(d[i][i] < 0 for i in range(n)) else "NO")
