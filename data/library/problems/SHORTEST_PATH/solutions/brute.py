n, m = map(int, input().split())
roads = [tuple(map(int, input().split())) for _ in range(m)]
distance = [float("inf")] * (n + 1)
distance[1] = 0
for _ in range(n):
    for a, b, c in roads:
        distance[b] = min(distance[b], distance[a] + c)
print(-1 if distance[n] == float("inf") else distance[n])
