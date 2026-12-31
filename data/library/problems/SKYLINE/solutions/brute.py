import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
houses = [read(3) for _ in range(n)]
outline, now = [], 0
for x in sorted({x for house in houses for x in house[:2]}):
    height = max((h for a, b, h in houses if a <= x < b), default=0)
    if height != now:
        now = height
        outline.append((x, now))
print(len(outline))
for change in outline:
    print(*change)
