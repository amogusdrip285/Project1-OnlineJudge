import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
cells = [(i, j) for i in range(n) for j in range(m)]
sea = [(i, j) for i, j in cells if data[2 + i][j] == "."]
print(max(min(abs(i - a) + abs(j - b) for a, b in sea) for i, j in cells))
