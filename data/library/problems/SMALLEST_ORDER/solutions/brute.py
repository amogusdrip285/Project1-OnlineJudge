import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
rules = [read(2) for _ in range(m)]
order, left = [], list(range(1, n + 1))
while left:
    free = [x for x in left if not any(b == x and a in left for a, b in rules)]
    if not free:
        order = [-1]
        break
    order.append(free[0])
    left.remove(free[0])
print(*order)
