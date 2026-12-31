import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

n = read(1)[0]
drive = [read(n) for _ in range(n)]
print(
    min(max(row[h] for row, h in zip(drive, order)) for order in permutations(range(n)))
)
