import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, t = read(2)
k = read(n)
s = 0
while sum(s // x for x in k) < t:
    s += 1
print(s)
