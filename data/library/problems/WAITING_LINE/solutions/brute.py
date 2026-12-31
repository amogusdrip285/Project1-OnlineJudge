import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

n = read(1)[0]
times = read(n)
print(
    min(
        sum(t * (n - 1 - i) for i, t in enumerate(order))
        for order in permutations(times)
    )
)
