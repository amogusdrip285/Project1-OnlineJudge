# By right end, keeping a mark at the last place of every value in a Fenwick tree.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[:2]
at_end = [[] for _ in range(n + 1)]
for i, (l, r) in enumerate(zip(data[n + 2 :: 2], data[n + 3 :: 2])):
    at_end[r].append((l, i))
tree = [0] * (n + 1)
last = {}
answer = [0] * q
for r in range(1, n + 1):
    x = data[r + 1]
    old = last.get(x, 0)
    while old and old <= n:
        tree[old] -= 1
        old += old & -old
    last[x] = i = r
    while i <= n:
        tree[i] += 1
        i += i & -i
    for l, question in at_end[r]:
        before = 0
        i = l - 1
        while i:
            before += tree[i]
            i &= i - 1
        answer[question] = len(last) - before
print("\n".join(map(str, answer)))
