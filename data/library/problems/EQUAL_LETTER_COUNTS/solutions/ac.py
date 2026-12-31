import sys
from collections import Counter

k, s = sys.stdin.read().split()
k = int(k)
total, state = Counter([(0,) * k]), [0] * k
for c in s:
    state["abcdefghijklmnopqrstuvwxyz".index(c)] += 1
    if all(state):
        state = [x - 1 for x in state]
    total[tuple(state)] += 1
print(sum(x * (x - 1) // 2 for x in total.values()))
