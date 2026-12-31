import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
near = [0] * n
for _ in range(n - 1):
    a, b = read(2)
    near[a - 1] |= 1 << b - 1
    near[b - 1] |= 1 << a - 1
answers = [0] * n
for black in range(1, 1 << n):
    seen = black & -black
    while True:
        more = seen
        for i in range(n):
            if seen >> i & 1:
                more |= near[i] & black
        if more == seen:
            break
        seen = more
    if seen == black:
        for i in range(n):
            answers[i] += black >> i & 1
for x in answers:
    print(x % m)
