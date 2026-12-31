import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
paths = [read(2) for _ in range(m)]
places = {x: x for x in range(1, n + 1)}
# After n steps, only walks that can go on forever are left.
walking = set(places)
for _ in range(n):
    walking = {a for a, b in paths if b in walking}
safe = [x for x in places if x not in walking]
print(len(safe))
print(*safe)
