import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    a, b = read(2)
    print(
        sum(all(x % int(d) == 0 for d in str(x) if d != "0") for x in range(a, b + 1))
    )
