import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import groupby

print(max(len(list(group)) for _, group in groupby(data[1:])))
