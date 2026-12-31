import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
t = read(n)
rules = [read(2) for _ in range(m)]
done = {}
while len(done) < n:
    ready = [
        i
        for i in range(1, n + 1)
        if i not in done and all(a in done for a, b in rules if b == i)
    ]
    if not ready:
        break
    for i in ready:
        done[i] = t[i - 1] + max([done[a] for a, b in rules if b == i], default=0)
print(max(done.values()) if len(done) == n else -1)
