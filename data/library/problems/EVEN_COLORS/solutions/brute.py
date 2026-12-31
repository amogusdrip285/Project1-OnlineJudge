import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
good = 0
for i in range(n):
    odd = set()
    for x in a[i:]:
        odd ^= {x}
        good += not odd
print(good)
