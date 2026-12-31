import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, k = read(2)
a = read(n)
print(
    min(
        max(sum(a[i:j]) for i, j in zip((0, *cuts), (*cuts, n)))
        for cuts in combinations(range(1, n), k - 1)
    )
)
