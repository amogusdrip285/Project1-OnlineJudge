import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache


@cache
def points(a):
    b = 1, *a, 1
    return max(
        (
            b[i] * b[i + 1] * b[i + 2] + points(a[:i] + a[i + 1 :])
            for i in range(len(a))
        ),
        default=0,
    )


print(points(tuple(read(read(1)[0]))))
