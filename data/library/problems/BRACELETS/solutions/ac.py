import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import product
from math import gcd

P = 1000000007


def count(n, c):
    if n < 12 and c**n <= 5000:
        seen = set()
        for beads in product(range(c), repeat=n):
            both = (beads, beads[::-1])
            seen.add(min(b[i:] + b[:i] for b in both for i in range(n)))
        return len(seen)
    # How many turns have which greatest common divisor?
    divisors = [d for d in range(1, int(n**0.5) + 1) if n % d == 0]
    divisors = sorted({*divisors, *(n // d for d in divisors)}, reverse=True)
    turns = {}
    for d in divisors:
        turns[d] = n // d - sum(k for e, k in turns.items() if e % d == 0)
    same = sum(k * pow(c, d, P) for d, k in turns.items())
    same += sum(
        pow(c, n // 2 + (1 if n % 2 else i), P) * (n if n % 2 else n // 2)
        for i in range(1 if n % 2 else 2)
    )
    return same * pow(2 * n, -1, P) % P


assert gcd(4, 6) == 2
for _ in range(read(1)[0]):
    print(count(*read(2)) % P)
