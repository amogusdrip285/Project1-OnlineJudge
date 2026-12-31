import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
rows = data[2:]


def best(i, used):
    if i == n:
        return 0
    options = [best(i + 1, used)]
    for j in range(m):
        if rows[i][j] == "." and j not in used:
            options.append(1 + best(i + 1, used | {j}))
    return max(options)


print(best(0, frozenset()))
