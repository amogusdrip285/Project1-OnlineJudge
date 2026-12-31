# Always the smallest course whose earlier courses are all done.
n, m = map(int, input().split())
rules = [tuple(map(int, input().split())) for _ in range(m)]
order = []
while len(order) < n:
    options = [
        c
        for c in range(1, n + 1)
        if c not in order and all(a in order for a, b in rules if b == c)
    ]
    if not options:
        order = ["IMPOSSIBLE"]
        break
    order.append(options[0])
print(*order)
