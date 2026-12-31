import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
boss = [0, 0, *read(n - 1)]
for _ in range(q):
    a, b = read(2)
    while b and b != a:
        b = boss[b]
    print("YES" if b else "NO")
