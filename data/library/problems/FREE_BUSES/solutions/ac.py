import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
free, paid = [[] for _ in range(n + 1)], [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, c = read(3)
    (paid if c else free)[a].append(b)
tickets = [-1] * (n + 1)
now, count = [1], 0
while now:
    level = []
    for x in now:
        if tickets[x] == -1:
            tickets[x] = count
            level.append(x)
            stack = [x]
            while stack:
                for y in free[stack.pop()]:
                    if tickets[y] == -1:
                        tickets[y] = count
                        level.append(y)
                        stack.append(y)
    now = [y for x in level for y in paid[x] if tickets[y] == -1]
    count += 1
print(*tickets[1:])
