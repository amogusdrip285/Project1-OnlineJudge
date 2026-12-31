import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import islice, permutations

n, k = read(2)
print(*next(islice(permutations(range(1, n + 1)), k - 1, None)))
