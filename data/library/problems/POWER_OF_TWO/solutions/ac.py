import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
print(n.bit_length() - 1 if n & (n - 1) == 0 else "NO")
