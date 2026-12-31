import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


s = data[0]
print(
    next(
        s[i : i + size]
        for size in range(len(s), 0, -1)
        for i in range(len(s) - size + 1)
        if s[i : i + size] == s[i : i + size][::-1]
    )
)
