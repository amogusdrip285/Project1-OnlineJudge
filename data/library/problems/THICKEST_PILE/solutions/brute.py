import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
sheets = [read(4) for _ in range(n)]
print(
    max(
        sum(a <= x < c and b <= y < d for a, b, c, d in sheets)
        for x, *_ in sheets
        for _, y, *_ in sheets
    )
)
