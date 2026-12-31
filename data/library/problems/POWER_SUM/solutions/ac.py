import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    a, n, m = read(3)
    if a == 1:
        print(n % m)
    elif a == 0:
        print(1 % m)
    else:
        big = m * (a - 1)
        print((pow(a, n, big) - 1) % big // (a - 1))
