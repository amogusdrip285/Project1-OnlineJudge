# Wrong: each person takes the quickest job that is still free.
n = int(input())
free = set(range(n))
total = 0
for _ in range(n):
    row = list(map(int, input().split()))
    job = min(free, key=lambda j: row[j])
    free.remove(job)
    total += row[job]
print(total)
