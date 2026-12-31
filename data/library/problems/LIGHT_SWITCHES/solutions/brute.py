import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
on = [0] * n
for _ in range(m):
    left, right = read(2)
    for i in range(left - 1, right):
        on[i] ^= 1
print(*on, sep="")
