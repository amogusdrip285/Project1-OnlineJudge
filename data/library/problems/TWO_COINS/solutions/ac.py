import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import gcd

for _ in range(read(1)[0]):
    a, b, c = read(3)
    g = gcd(a, b)
    if c % g:
        print(-1)
        continue
    a, b, c = a // g, b // g, c // g
    x = pow(a, -1, b) * c % b if b > 1 else 0
    print(f"{x} {(c - a * x) // b}" if a * x <= c else -1)
