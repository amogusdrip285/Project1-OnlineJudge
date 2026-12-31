n, m = map(int, input().split())
out = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    out[a].append(b)


def reach(start):
    order = [start]
    for a in order:
        order += {b for b in out[a]} - set(order)
    return set(order)


reached = [reach(a) for a in range(n + 1)]
districts = {
    frozenset(b for b in reached[a] if a in reached[b]) for a in range(1, n + 1)
}
print(len(districts), max(map(len, districts)))
