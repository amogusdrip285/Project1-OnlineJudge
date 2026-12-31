# Wrong: a plain queue gives a valid order, but not the smallest one.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
after = [[] for _ in range(n + 1)]
waiting = [0] * (n + 1)
for a, b in zip(data[2::2], data[3::2]):
    after[a].append(b)
    waiting[b] += 1
order = [i for i in range(1, n + 1) if not waiting[i]]
for a in order:
    for b in after[a]:
        waiting[b] -= 1
        if not waiting[b]:
            order.append(b)
print(*order if len(order) == n else ["IMPOSSIBLE"])
