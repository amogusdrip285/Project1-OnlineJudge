import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

words = sorted({"".join(p) for p in permutations(data[0])})
print(len(words))
print("\n".join(words))
