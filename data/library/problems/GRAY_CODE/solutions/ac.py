import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
print(*(f"{i ^ i >> 1:0{n}b}" for i in range(1 << n)), sep="\n")
