import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
peaks = [y for x, y, z in zip(a, a[1:], a[2:]) if x < y > z]
print(len(peaks), max(peaks, default=0))
