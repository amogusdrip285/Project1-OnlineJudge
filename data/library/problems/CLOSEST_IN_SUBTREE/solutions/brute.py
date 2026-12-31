import itertools
import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = [0, *read(n)]
parent = [0, 0, *read(n - 1)]


def below(x):
    return [a[x], *(v for y in range(2, n + 1) if parent[y] == x for v in below(y))]


answers = []
for x in range(1, n + 1):
    part = sorted(below(x))
    answers.append(min((q - p for p, q in itertools.pairwise(part)), default=-1))
print(*answers)
