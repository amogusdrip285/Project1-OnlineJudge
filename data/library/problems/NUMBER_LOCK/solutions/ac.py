import sys

start, goal, _, *blocked = sys.stdin.read().split()
seen, now, moves = {start, *blocked}, [start], 0
while now and goal not in now:
    moves += 1
    after = []
    for s in now:
        for i in range(4):
            for step in (1, 9):
                t = s[:i] + str((int(s[i]) + step) % 10) + s[i + 1 :]
                if t not in seen:
                    seen.add(t)
                    after.append(t)
    now = after
print(moves if now else -1)
