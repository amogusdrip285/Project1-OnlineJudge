import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
flights = [read(3) for _ in range(m)]
far = 10**18
answers = []
for cheap in range(m):
    dist = [far] * (n + 1)
    dist[1] = 0
    for _ in range(n):
        for i, (a, b, c) in enumerate(flights):
            dist[b] = min(dist[b], dist[a] + (c // 2 if i == cheap else c))
    answers.append(dist[n])
print(min(answers) if min(answers) < far // 2 else -1)
