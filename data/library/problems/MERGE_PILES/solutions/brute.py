import itertools
import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def best(piles):
    if len(piles) == 1:
        return 0
    return min(
        a + b + best((*piles[:i], a + b, *piles[i + 2 :]))
        for i, (a, b) in enumerate(itertools.pairwise(piles))
    )


print(best(tuple(read(read(1)[0]))))
