import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


primes = [p for p in range(2, 31623) if all(p % d for d in range(2, int(p**0.5) + 1))]
for n in read(read(1)[0]):
    top = bottom = 1
    rest = n
    for p in primes:
        if p * p > rest:
            break
        if rest % p == 0:
            top, bottom = top * (p - 1), bottom * p
            while rest % p == 0:
                rest //= p
    if rest > 1:
        top, bottom = top * (rest - 1), bottom * rest
    print(n // bottom * top)
