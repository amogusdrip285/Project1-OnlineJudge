import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import product

n, c = read(2)
if c ** (n * n if n < 5 else 99) <= 20000:
    seen = set()
    for tile in product(range(c), repeat=n * n):
        turns = [tile]
        for _ in range(3):
            last = turns[-1]
            turns.append(
                tuple(last[(n - 1 - x) * n + y] for y in range(n) for x in range(n))
            )
        seen.add(min(turns))
    print(len(seen) % 1000000007)
else:
    # Rings of 4 fields each, and one field in the middle if n is odd
    p, middle = 1000000007, n % 2
    rings = (n * n - middle) // 4
    total = (pow(c, 4 * rings, p) + pow(c, 2 * rings, p) + 2 * pow(c, rings, p)) * pow(
        c, middle, p
    )
    print(total * pow(4, -1, p) % p)
