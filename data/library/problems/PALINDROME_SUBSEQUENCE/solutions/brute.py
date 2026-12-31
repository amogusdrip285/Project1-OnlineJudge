import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


s = data[0]
best = 0
for mask in range(1, 1 << len(s)):
    rest = [c for i, c in enumerate(s) if mask >> i & 1]
    if rest == rest[::-1]:
        best = max(best, len(rest))
print(best)
