import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
worlds = list(range(1 << n))
for _ in range(q):
    t, a, b = read(3)
    fits = [w for w in worlds if ((w >> a - 1 ^ w >> b - 1) & 1) == t - 1]
    print("OK" if fits else "LIE")
    worlds = fits or worlds
