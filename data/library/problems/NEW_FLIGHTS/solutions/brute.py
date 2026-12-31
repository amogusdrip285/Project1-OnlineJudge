import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, m = read(2)
flights = [read(2) for _ in range(m)]


def connected(edges):
    for start, end in ((0, 1), (1, 0)):
        seen = {1}
        for _ in range(n):
            seen |= {e[end] for e in edges if e[start] in seen}
        if len(seen) < n:
            return False
    return True


pairs = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]
count = 0
while not any(connected(flights + list(new)) for new in combinations(pairs, count)):
    count += 1
print(count)
