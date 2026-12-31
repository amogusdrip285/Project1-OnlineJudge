import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

print(*sorted(x for x, c in Counter(read(read(1)[0])).items() if c == 1))
