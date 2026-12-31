import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
earns, costs = read(n), read(m)
needs = [set(read(read(1)[0])) for _ in range(n)]
best = 0
for chosen in range(1 << n):
    picked = [i for i in range(n) if chosen >> i & 1]
    machines = set().union(*[needs[i] for i in picked])
    best = max(
        best, sum(earns[i] for i in picked) - sum(costs[j - 1] for j in machines)
    )
print(best)
