import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
colors = [set(), *({c} for c in data[1 : n + 1])]
near = [[] for _ in range(n + 1)]
for a, b in zip(data[n + 1 :: 2], data[n + 2 :: 2]):
    near[a].append(b)
    near[b].append(a)
parent = [0] * (n + 1)
order = [1]
for a in order:
    for b in near[a]:
        if b != parent[a]:
            parent[b] = a
            order.append(b)
answer = [0] * (n + 1)
for a in reversed(order):
    mine, above = colors[a], colors[parent[a]]
    answer[a] = len(mine)
    if len(mine) > len(above):
        mine, above = above, mine
    above |= mine
    colors[parent[a]] = above
    colors[a] = None
print(*answer[1:])
