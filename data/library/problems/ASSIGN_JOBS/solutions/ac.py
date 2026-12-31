# Best time for each set of jobs handed to the first people.
n = int(input())
best = {0: 0}
for _ in range(n):
    row = list(map(int, input().split()))
    following = {}
    for used, total in best.items():
        for job, cost in enumerate(row):
            if not used >> job & 1:
                key = used | 1 << job
                following[key] = min(following.get(key, 10**9), total + cost)
    best = following
print(best[2**n - 1])
