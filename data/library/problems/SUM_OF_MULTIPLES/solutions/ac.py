import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
print(sum(i for i in range(n + 1) if i % 3 == 0 or i % 5 == 0))
