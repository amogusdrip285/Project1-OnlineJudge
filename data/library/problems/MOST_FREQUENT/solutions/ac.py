import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

count = Counter(read(read(1)[0]))
print(*min(count.items(), key=lambda item: (-item[1], item[0])))
