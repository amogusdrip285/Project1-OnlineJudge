import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

n = read(1)[0]
tasks = [read(3) for _ in range(n)]
best = 10**18
for order in permutations(tasks):
    day = fine = 0
    for t, d, c in order:
        day += t
        fine += c * max(0, day - d)
    best = min(best, fine)
print(best)
