import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def wins(n):
    return n == 0 or any(n >= take and not small[n - take] for take in (1, 3, 4))


small = []
for n in range(100):
    small.append(wins(n))
# The pattern repeats after 7 stones.
for n in read(read(1)[0]):
    print("FIRST" if small[n % 7 + 14] else "SECOND")
