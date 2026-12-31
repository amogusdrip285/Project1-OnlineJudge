import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
rows = data[2:]
print(
    max(
        (
            k
            for k in range(1, min(n, m) + 1)
            for i in range(n - k + 1)
            for j in range(m - k + 1)
            if all(row[j : j + k] == "." * k for row in rows[i : i + k])
        ),
        default=0,
    )
)
