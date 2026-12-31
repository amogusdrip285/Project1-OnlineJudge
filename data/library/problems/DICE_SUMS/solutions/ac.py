import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = b = c = d = e = 0
f = 1
for _ in range(n):
    a, b, c, d, e, f = b, c, d, e, f, (a + b + c + d + e + f) % 1000000007
print(f)
