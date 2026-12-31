import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, q = read(3)
lines = [read(2) for _ in range(m)]
for _ in range(q):
    x, y = read(2)
    trains = 0
    while x < y:
        far = max([b for a, b in lines if a <= x], default=x)
        if far <= x:
            trains = -1
            break
        x = far
        trains += 1
    print(trains)
