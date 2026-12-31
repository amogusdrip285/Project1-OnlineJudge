import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
