# Wrong: looks at the group of person 1 only.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
near = [[] for _ in range(n + 1)]
for a, b in zip(data[2::2], data[3::2]):
    near[a].append(b)
    near[b].append(a)
team = {1: 0}
order = [1]
answer = "YES"
for a in order:
    for b in near[a]:
        if b not in team:
            team[b] = 1 - team[a]
            order.append(b)
        elif team[b] == team[a]:
            answer = "NO"
print(answer)
