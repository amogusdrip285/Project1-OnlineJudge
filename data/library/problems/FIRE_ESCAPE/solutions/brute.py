import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
cells = {(i, j): data[2 + i][j] for i in range(n) for j in range(m)}
fire = {c for c in cells if cells[c] == "F"}
me = {c for c in cells if cells[c] == "A"}


def spread(group):
    return {
        (x + a, y + b) for x, y in group for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0))
    } | group


answer = -1
for minute in range(1, n * m + 2):
    if any(step not in cells for step in spread(me)):
        answer = minute
        break
    walked = {c for c in spread(me) if cells[c] != "#" and c not in fire}
    fire = {c for c in spread(fire) if cells.get(c, "#") != "#"}
    me = walked - fire
print(answer)
