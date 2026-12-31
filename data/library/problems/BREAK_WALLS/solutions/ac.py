# Explore everything reachable with 0 walls, then with 1 more wall, and so on.
import sys

rows = sys.stdin.read().split()
n, m = int(rows[0]), int(rows[1])
width = m + 2
maze = " " * width + "".join(f" {row} " for row in rows[2:]) + " " * width
unseen = [c != " " for c in maze]
start, end = width + 1, n * width + m
unseen[start] = False
stack, walls = [start], []
broken = 0
while unseen[end]:
    if not stack:
        stack, walls = walls, []
        broken += 1
    while stack:
        at = stack.pop()
        for cell in (at - 1, at + 1, at - width, at + width):
            if unseen[cell]:
                unseen[cell] = False
                (walls if maze[cell] == "#" else stack).append(cell)
print(broken)
