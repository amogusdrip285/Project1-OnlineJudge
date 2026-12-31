import sys

n, m, *rows = sys.stdin.read().split()
n, m = int(n), int(m)
rooms = {
    (y, x): i
    for i, (y, x) in enumerate(
        (y, x) for y in range(n) for x in range(m) if rows[y][x] == "."
    )
}
near = [
    [rooms[p] for p in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)) if p in rooms]
    for y, x in rooms
]
everything, last = (1 << len(rooms)) - 1, len(rooms) - 1
states = {(1, 0): 1}
for _ in range(last):
    after = {}
    for (seen, i), ways in states.items():
        for j in near[i]:
            if not seen >> j & 1 and (j != last or seen | 1 << j == everything):
                key = seen | 1 << j, j
                after[key] = after.get(key, 0) + ways
    states = after
print(states.get((everything, last), 0))
