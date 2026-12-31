import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a, b = read(2)
presses = 0
while b > a:
    presses += 1
    b = b + 1 if b % 2 else b // 2
print(presses + a - b)
