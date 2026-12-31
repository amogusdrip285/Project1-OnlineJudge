import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import gcd

for _ in range(read(1)[0]):
    a, b, m = read(3)
    g = gcd(a, m)
    if m <= 1000:
        print(next((x for x in range(m) if a * x % m == b), -1))
    else:
        print(-1 if b % g else b // g * pow(a // g, -1, m // g) % (m // g))
