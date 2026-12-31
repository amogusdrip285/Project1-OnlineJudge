import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, q = read(3)
roads = [read(2) for _ in range(m)]


def connected(a, b, roads):
    todo = [a]
    for x in todo:
        todo += {y for road in roads for u, y in (road, road[::-1]) if u == x} - {*todo}
    return b in todo


for _ in range(q):
    a, b = read(2)
    fine = connected(a, b, roads) and all(
        connected(a, b, roads[:i] + roads[i + 1 :]) for i in range(m)
    )
    print("YES" if fine else "NO")
