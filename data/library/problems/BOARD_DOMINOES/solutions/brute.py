import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)


def best(free):
    if not free:
        return 0
    i, j = min(free)
    rest = free - {(i, j)}
    options = [best(rest)]
    for to in ((i + 1, j), (i, j + 1)):
        if to in rest:
            options.append(1 + best(rest - {to}))
    return max(options)


print(
    best(frozenset((i, j) for i in range(n) for j in range(m) if data[2 + i][j] == "."))
)
