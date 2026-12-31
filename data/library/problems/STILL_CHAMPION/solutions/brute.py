import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
points = read(n)
plays = [read(n) for _ in range(n)]
ends = {tuple(points)}
for i in range(n):
    for j in range(i):
        for _ in range(plays[i][j]):
            ends = {
                tuple(p + (k == w) for k, p in enumerate(end))
                for end in ends
                for w in (i, j)
            }
for team in range(n):
    print("YES" if any(end[team] == max(end) for end in ends) else "NO")
