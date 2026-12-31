import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
a = read(n * m)
steps = [(abs(a[i] - a[i + 1]), i, i + 1) for i in range(n * m) if (i + 1) % m]
steps += [(abs(a[i] - a[i + m]), i, i + m) for i in range(n * m - m)]
steps.sort()
boss = list(range(n * m))


def find(x):
    while boss[x] != x:
        boss[x] = x = boss[boss[x]]
    return x


answer = 0
for step, i, j in steps:
    if find(0) == find(n * m - 1):
        break
    boss[find(i)] = find(j)
    answer = step
print(answer)
