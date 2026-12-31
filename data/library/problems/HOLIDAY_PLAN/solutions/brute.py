import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import pairwise, product

n = read(1)[0]
fun = [read(3) for _ in range(n)]
print(
    max(
        sum(day[c] for day, c in zip(fun, plan))
        for plan in product(range(3), repeat=n)
        if all(x != y for x, y in pairwise(plan))
    )
)
