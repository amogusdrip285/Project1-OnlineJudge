import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, k = data[:3]
near = [[] for _ in range(n + 1)]
for a, b in zip(data[3 + k :: 2], data[4 + k :: 2]):
    near[a].append(b)
    near[b].append(a)
distance = [-1] * (n + 1)
layer, steps = data[3 : 3 + k], 0
for a in layer:
    distance[a] = 0
while layer:
    steps += 1
    following = []
    for a in layer:
        for b in near[a]:
            if distance[b] < 0:
                distance[b] = steps
                following.append(b)
    layer = following
print(*distance[1:])
