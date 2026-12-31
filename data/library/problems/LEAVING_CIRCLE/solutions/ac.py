import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
cards = read(n)
print(*[cards.pop(k - 1) for k in read(n)])
