import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
best, p = None, 2
while m > 1:
    if p * p > m:
        p = m
    power = 0
    while m % p == 0:
        m //= p
        power += 1
    if power:
        digits, rest = 0, n
        while rest:
            digits += rest % p
            rest //= p
        # Legendre: the exponent of p in n! is (n - digit sum of n in base p) / (p - 1).
        k = (n - digits) // (p - 1) // power
        best = k if best is None else min(best, k)
    p += 1
print(best)
