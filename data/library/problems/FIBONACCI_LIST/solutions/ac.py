import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


f = [0, 1]
while len(f) < 90:
    f.append(f[-1] + f[-2])
print(*f[: read(1)[0]])
