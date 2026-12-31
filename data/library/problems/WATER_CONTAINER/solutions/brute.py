import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
h = read(n)
print(max((j - i) * min(h[i], h[j]) for j in range(n) for i in range(j)))
