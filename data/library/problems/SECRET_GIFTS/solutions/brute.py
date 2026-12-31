import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

n = read(1)[0]
print(
    sum(all(i != x for i, x in enumerate(p)) for p in permutations(range(n)))
    % (10**9 + 7)
)
