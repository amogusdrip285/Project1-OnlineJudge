import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
coins = read(n)
tunnels = [read(2) for _ in range(m)]
states = {(i, 1 << i) for i in range(n)}
todo = list(states)
for x, taken in todo:
    for a, b in tunnels:
        state = (b - 1, taken | 1 << b - 1)
        if a - 1 == x and state not in states:
            states.add(state)
            todo.append(state)
print(max(sum(coins[i] for i in range(n) if taken >> i & 1) for _, taken in states))
