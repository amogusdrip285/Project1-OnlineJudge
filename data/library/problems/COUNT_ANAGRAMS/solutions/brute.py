import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

print(len(set(permutations(data[0]))) % (10**9 + 7))
