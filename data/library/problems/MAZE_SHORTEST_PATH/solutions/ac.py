import sys

rows = sys.stdin.read().split()
n, m = int(rows[0]), int(rows[1])
width = m + 2
maze = "#" * width + "".join(f"#{row}#" for row in rows[2:]) + "#" * width
start, end = maze.index("S"), maze.index("E")
free = [c != "#" for c in maze]
free[start] = False
layer, steps, answer = [start], 0, -1
while layer and answer < 0:
    steps += 1
    following = []
    for at in layer:
        for cell in (at - 1, at + 1, at - width, at + width):
            if free[cell]:
                free[cell] = False
                following.append(cell)
                if cell == end:
                    answer = steps
    layer = following
print(answer)
