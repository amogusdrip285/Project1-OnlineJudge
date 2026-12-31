n, q = map(int, input().split())
value = [0, *map(int, input().split())]
near = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    near[a].append(b)
    near[b].append(a)
for _ in range(q):
    kind, a, b = map(int, input().split())
    if kind == 1:
        value[a] = b
        continue
    highest = {a: value[a]}
    order = [a]
    for x in order:
        for y in near[x]:
            if y not in highest:
                highest[y] = max(highest[x], value[y])
                order.append(y)
    print(highest[b])
