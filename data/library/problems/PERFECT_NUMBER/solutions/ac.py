import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
total, rest, d = 1, n, 2
while d * d <= rest:
    power = 1
    while rest % d == 0:
        rest //= d
        power = power * d + 1
    total *= power
    d += 1
if rest > 1:
    total *= rest + 1
total -= n
print("PERFECT" if total == n else "POOR" if total < n else "RICH")
