import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def shape(n):
    parent = [0, 0, *read(n - 1)]

    def write(x):
        return (
            "("
            + "".join(sorted(write(y) for y in range(2, n + 1) if parent[y] == x))
            + ")"
        )

    return write(1)


for _ in range(read(1)[0]):
    n = read(1)[0]
    print("YES" if shape(n) == shape(n) else "NO")
