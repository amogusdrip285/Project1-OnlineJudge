import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    a, n, m = read(3)
    # Exact division works if the power is computed modulo m * (a - 1).
    print(
        n % m
        if a == 1
        else (pow(a, n, m * abs(a - 1)) - 1) // (a - 1) % m
        if a > 1
        else 1 % m
    )
