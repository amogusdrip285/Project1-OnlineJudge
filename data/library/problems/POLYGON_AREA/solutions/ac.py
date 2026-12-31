import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
corners = [read(2) for _ in range(n)]
# Trapezoids between each side and the x axis.
print(
    abs(
        sum(
            (c - a) * (b + d)
            for (a, b), (c, d) in zip(corners, corners[1:] + corners[:1])
        )
    )
)
