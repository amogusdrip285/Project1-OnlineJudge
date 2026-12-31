import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


small = [p for p in range(2, 1500) if is_prime(p)]
for n in read(read(1)[0]):
    p = next(
        p
        for p in small
        if n - p > 1 and all((n - p) % d or n - p == d for d in small if d * d <= n - p)
    )
    print(p, n - p)
