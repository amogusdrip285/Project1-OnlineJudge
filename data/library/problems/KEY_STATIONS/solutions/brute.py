import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
lines = [read(2) for _ in range(m)]
keys = []
for closed in range(1, n + 1):
    open_lines = [e for e in lines if closed not in e]
    seen = {2 if closed == 1 else 1}
    for _ in range(n):
        for a, b in open_lines:
            if a in seen or b in seen:
                seen |= {a, b}
    if len(seen) < n - 1:
        keys.append(closed)
print(len(keys))
print(*keys)
