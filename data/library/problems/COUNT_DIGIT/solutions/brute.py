import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, d = data
print(sum(str(x).count(d) for x in range(1, int(n) + 1)))
