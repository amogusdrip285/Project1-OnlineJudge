import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a, b = read(n), read(n)
cost = [0]
for i in range(1, n):
    cost.append(min(cost[j] + b[j] * a[i] for j in range(i)))
print(cost[-1])
