import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import accumulate, permutations

n = read(1)[0]
tasks = [read(2) for _ in range(n)]
print(
    min(
        max(0, *(f - d for f, (_, d) in zip(accumulate(t for t, _ in order), order)))
        for order in permutations(tasks)
    )
)
