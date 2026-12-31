n, w = map(int, input().split())
best = [0] * (w + 1)
for _ in range(n):
    weight, value = map(int, input().split())
    if weight <= w:
        taken = [b + value for b in best[: w - weight + 1]]
        best[weight:] = map(max, best[weight:], taken)
print(best[w])
