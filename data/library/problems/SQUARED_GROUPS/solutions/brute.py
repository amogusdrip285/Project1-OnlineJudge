import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, c = read(2)
a = read(n)
best = [0]
for i in range(1, n + 1):
    best.append(min(best[j] + sum(a[j:i]) ** 2 + c for j in range(i)))
print(best[n])
