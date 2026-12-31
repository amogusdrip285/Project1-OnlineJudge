import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
edges = [read(2) for _ in range(n - 1)]
print(
    sum(
        all(not (mask >> a - 1 & 1 and mask >> b - 1 & 1) for a, b in edges)
        for mask in range(1 << n)
    )
    % 1000000007
)
