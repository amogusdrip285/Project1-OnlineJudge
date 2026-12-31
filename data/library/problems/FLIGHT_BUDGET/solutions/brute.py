import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
flights = [read(4) for _ in range(m)]
best = {(1, 0): 0}
for _ in range(n):
    for (x, paid), d in [*best.items()]:
        for a, b, t, c in flights:
            if a == x and paid + c <= k and d + t < best.get((b, paid + c), 10**18):
                best[b, paid + c] = d + t
print(min((d for (x, _), d in best.items() if x == n), default=-1))
