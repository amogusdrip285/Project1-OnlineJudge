lines = []
for _ in range(int(input())):
    kind, *rest = map(int, input().split())
    if kind == 1:
        lines.append(rest)
    else:
        print(min(m * rest[0] + c for m, c in lines))
