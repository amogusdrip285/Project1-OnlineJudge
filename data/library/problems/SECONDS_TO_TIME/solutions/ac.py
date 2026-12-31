import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


s = read(1)[0]
minutes, s = divmod(s, 60)
hours, minutes = divmod(minutes, 60)
print(f"{hours}:{minutes:02}:{s:02}")
