# Wrong: takes all levels with an even or all with an odd distance from the director.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
fun = [0, *data[1 : n + 1]]
team = [[] for _ in range(n + 1)]
for a, b in zip(data[n + 1 :: 2], data[n + 2 :: 2]):
    team[a].append(b)
total = [0, 0]
layer, side = [1], 0
while layer:
    total[side] += sum(fun[a] for a in layer)
    layer = [b for a in layer for b in team[a]]
    side = 1 - side
print(max(total))
