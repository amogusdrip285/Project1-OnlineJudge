import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
primes = {2, 3, 5, 7, 11, 13, 17, 19, 23}
rings = [[1]]
for _ in range(n - 1):
    rings = [
        [*a, x]
        for a in rings
        for x in range(2, n + 1)
        if x not in a and a[-1] + x in primes
    ]
rings = [a for a in rings if a[-1] + 1 in primes]
print(len(rings))
print(*(rings[0] if rings else [-1]))
