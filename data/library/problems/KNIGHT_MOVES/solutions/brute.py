import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, a, b, c, d = read(5)
seen = {(a, b)}
steps = 0
while (c, d) not in seen:
    more = {
        (x + dx, y + dy)
        for x, y in seen
        for dx in (-2, -1, 1, 2)
        for dy in (-2, -1, 1, 2)
        if abs(dx) != abs(dy) and 1 <= x + dx <= n and 1 <= y + dy <= n
    }
    if more <= seen:
        steps = -1
        break
    seen |= more
    steps += 1
print(steps)
