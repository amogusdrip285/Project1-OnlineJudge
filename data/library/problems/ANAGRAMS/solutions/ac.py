import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

for a, b in zip(data[1::2], data[2::2]):
    print("YES" if Counter(a) == Counter(b) else "NO")
