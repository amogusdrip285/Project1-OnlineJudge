import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, limit = read(2)
levels = [read(2) for _ in range(n)]
best = -1
for mask in range(1 << n):
    used = time = 0
    fine = True
    for i, (t, s) in enumerate(levels, 1):
        boost = mask >> i - 1 & 1
        used += boost
        time += s if boost else t
        fine = fine and used <= (i + 1) // 2
    if fine and time <= limit and (best < 0 or used < best):
        best = used
print(best)
