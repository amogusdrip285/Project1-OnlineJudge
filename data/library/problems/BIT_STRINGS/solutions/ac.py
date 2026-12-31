import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
print(*(f"{x:0{n}b}" for x in range(1 << n) if x & x >> 1 == 0), sep="\n")
