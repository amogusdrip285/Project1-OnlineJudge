n, k = map(int, input().split())
a = list(map(int, input().split()))
prefix = [0]
for x in a:
    prefix.append(prefix[-1] + x)
FAR = float("inf")
best = [0] + [FAR] * n
for _ in range(k):
    best = [
        min((best[i] + (prefix[j] - prefix[i]) ** 2 for i in range(j)), default=FAR)
        for j in range(n + 1)
    ]
print(best[n])
