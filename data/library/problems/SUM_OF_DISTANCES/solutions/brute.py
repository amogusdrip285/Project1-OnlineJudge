n = int(input())
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    near[a].append(b)
    near[b].append(a)
answer = []
for start in range(1, n + 1):
    distance = {start: 0}
    order = [start]
    for a in order:
        for b in near[a]:
            if b not in distance:
                distance[b] = distance[a] + 1
                order.append(b)
    answer.append(sum(distance.values()))
print(*answer)
