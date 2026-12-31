import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, q = read(3)
board = [[0] * m for _ in range(n)]
for _ in range(q):
    a, b, c, d, x = read(5)
    for i in range(a - 1, c):
        for j in range(b - 1, d):
            board[i][j] += x
for row in board:
    print(*row)
