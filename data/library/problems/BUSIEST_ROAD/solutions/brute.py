import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
roads = [read(2) for _ in range(n - 1)]
trips = [read(2) for _ in range(m)]
answers = []
for i in range(n - 1):
    group = list(range(n + 1))
    for a, b in roads[:i] + roads[i + 1 :]:
        old, new = group[a], group[b]
        group = [new if g == old else g for g in group]
    answers.append(sum(group[a] != group[b] for a, b in trips))
print(*answers)
