import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import factorial

n = read(1)[0]
left = list(range(1, n + 1))
position = 1
for x in read(n):
    position += left.index(x) * factorial(len(left) - 1)
    left.remove(x)
print(position)
