# Peel off the people who have nobody left below them.
import sys

data = list(map(int, sys.stdin.read().split()))
n = data[0]
boss = [0, 0, *data[1:]]
waiting = [0] * (n + 1)
for b in boss[2:]:
    waiting[b] += 1
size = [0] * (n + 1)
ready = [i for i in range(1, n + 1) if waiting[i] == 0]
for person in ready:
    b = boss[person]
    if b:
        size[b] += size[person] + 1
        waiting[b] -= 1
        if waiting[b] == 0:
            ready.append(b)
print(*size[1:])
