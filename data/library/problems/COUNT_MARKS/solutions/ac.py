import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

for mark, count in sorted(Counter(map(int, data[1:])).items()):
    print(mark, count)
