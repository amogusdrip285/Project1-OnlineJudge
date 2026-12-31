import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations, combinations_with_replacement

n, m = read(2)
roads = [tuple(read(2)) for _ in range(m)]


def connected(roads):
    todo = [1]
    for x in todo:
        todo += {y for road in roads for u, y in (road, road[::-1]) if u == x} - {*todo}
    return len(todo) == n


def safe(roads):
    return all(connected(roads[:i] + roads[i + 1 :]) for i in range(len(roads)))


pairs = list(combinations(range(1, n + 1), 2))
k = 0
while not any(safe([*roads, *new]) for new in combinations_with_replacement(pairs, k)):
    k += 1
print(k)
