import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
jump = dict(read(2) for _ in range(k))
reached, now, throws = {1}, [1], 0
while now and n not in reached:
    throws += 1
    after = []
    for x in now:
        for y in range(x + 1, min(n, x + 6) + 1):
            y = jump.get(y, y)
            if y not in reached:
                reached.add(y)
                after.append(y)
    now = after
print(throws if n in reached else -1)
