n, k = map(int, input().split())
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    near[a].append(b)
    near[b].append(a)
pairs = 0
for start in range(1, n + 1):
    layer = [(start, 0)]
    for _ in range(k):
        layer = [(b, a) for a, before in layer for b in near[a] if b != before]
    pairs += len(layer)
print(pairs // 2)
