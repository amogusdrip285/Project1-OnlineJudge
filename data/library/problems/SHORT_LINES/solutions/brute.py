import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


pieces = []
for _ in range(read(1)[0]):
    if read(1)[0] == 1:
        pieces.append(read(4))
    else:
        x = read(1)[0]
        print(max((k * x + b for l, r, k, b in pieces if l <= x <= r), default="NONE"))
