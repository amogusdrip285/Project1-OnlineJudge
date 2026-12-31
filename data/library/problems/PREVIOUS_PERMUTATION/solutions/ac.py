import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
i = n - 2
while i >= 0 and a[i] < a[i + 1]:
    i -= 1
if i < 0:
    print("FIRST")
else:
    j = n - 1
    while a[j] > a[i]:
        j -= 1
    a[i], a[j] = a[j], a[i]
    print(*a[: i + 1], *a[:i:-1])
