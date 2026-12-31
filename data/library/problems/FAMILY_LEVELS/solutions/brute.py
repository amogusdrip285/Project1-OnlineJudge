import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
parent = [0, 0, *read(n - 1)]
counts = [0] * n
for person in range(1, n + 1):
    level = 0
    while person != 1:
        person = parent[person]
        level += 1
    counts[level] += 1
print(*[count for count in counts if count])
