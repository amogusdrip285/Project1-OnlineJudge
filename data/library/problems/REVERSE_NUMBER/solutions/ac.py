import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
turned = int(str(abs(n))[::-1])
print(-turned if n < 0 else turned)
