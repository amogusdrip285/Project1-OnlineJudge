import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
count = 1
p = 2
while p * p <= n:
    power = 1
    while n % p == 0:
        n //= p
        power += 1
    count *= power
    p += 1
print(count * (2 if n > 1 else 1))
