import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
up, down = [1] * n, [1] * n
for i in range(n):
    for j in range(i):
        if a[j] < a[i]:
            up[i] = max(up[i], down[j] + 1)
        if a[j] > a[i]:
            down[i] = max(down[i], up[j] + 1)
print(max(up + down))
