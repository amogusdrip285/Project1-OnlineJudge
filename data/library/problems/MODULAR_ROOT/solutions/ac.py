import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def root(a, p):
    if p < 100:
        return next((x for x in range(p) if x * x % p == a), -1)
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return -1
    # Cipolla: compute (b + w)^((p+1)/2), where w * w = b * b - a is not a square.
    b = 0
    while pow(b * b - a, (p - 1) // 2, p) != p - 1:
        b += 1
    square = (b * b - a) % p
    x, y, u, v, e = 1, 0, b, 1, (p + 1) // 2
    while e:
        if e & 1:
            x, y = (x * u + y * v * square) % p, (x * v + y * u) % p
        u, v = (u * u + v * v * square) % p, 2 * u * v % p
        e >>= 1
    return min(x, p - x)


for _ in range(read(1)[0]):
    print(root(*read(2)))
