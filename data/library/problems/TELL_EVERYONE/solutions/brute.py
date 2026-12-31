import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, m = read(2)
lists = [read(2) for _ in range(m)]


def heard(told):
    todo = list(told)
    for x in todo:
        todo += {b for a, b in lists if a == x} - {*todo}
    return len(todo)


print(
    next(
        k
        for k in range(1, n + 1)
        if any(heard(c) == n for c in combinations(range(1, n + 1), k))
    )
)
