n, m = map(int, input().split())
cables = [tuple(map(int, input().split())) for _ in range(m)]


def parts(skip):
    group = list(range(n + 1))
    for i, (a, b) in enumerate(cables):
        if i != skip and group[a] != group[b]:
            old, new = group[a], group[b]
            group = [new if g == old else g for g in group]
    return len(set(group))


normal = parts(-1)
critical = [i + 1 for i in range(m) if parts(i) > normal]
print(len(critical))
print(*critical)
