import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
fun = [0, *data[1 : n + 1]]
boss = [0] * (n + 1)
waiting = [0] * (n + 1)
for a, b in zip(data[n + 1 :: 2], data[n + 2 :: 2]):
    boss[b] = a
    waiting[a] += 1
without = [0] * (n + 1)
ready = [i for i in range(1, n + 1) if not waiting[i]]
for b in ready:
    a = boss[b]
    if a:
        fun[a] += without[b]
        without[a] += max(fun[b], without[b])
        waiting[a] -= 1
        if not waiting[a]:
            ready.append(a)
print(max(fun[1], without[1]))
