import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
events = []
for _ in range(n):
    a, b = read(2)
    events += [(a, 0), (b, 1)]
merged = []
active = 0
for when, kind in sorted(events):
    if kind == 0:
        if active == 0:
            start = when
        active += 1
    else:
        active -= 1
        if active == 0:
            merged.append((start, when))
print(len(merged))
for slot in merged:
    print(*slot)
