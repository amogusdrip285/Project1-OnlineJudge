import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
sees = [1 << i for i in range(n)]
for _ in range(n - 1):
    a, b = read(2)
    sees[a - 1] |= 1 << b - 1
    sees[b - 1] |= 1 << a - 1
best = n
for mask in range(1 << n):
    seen = 0
    for i in range(n):
        if mask >> i & 1:
            seen |= sees[i]
    if seen == (1 << n) - 1:
        best = min(best, mask.bit_count())
print(best)
