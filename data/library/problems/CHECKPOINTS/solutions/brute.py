import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
cost = read(n)
reach = [[i == j for j in range(n)] for i in range(n)]
for _ in range(m):
    a, b = read(2)
    reach[a - 1][b - 1] = True
for k in range(n):
    for i in range(n):
        for j in range(n):
            reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
best, ways = None, 0
for posts in range(1, 1 << n):
    chosen = [i for i in range(n) if posts >> i & 1]
    if all(any(reach[i][j] and reach[j][i] for i in chosen) for j in range(n)):
        price = sum(cost[i] for i in chosen), len(chosen)
        if best is None or price < best:
            best, ways = price, 0
        ways += price == best
print(best[0], ways)
