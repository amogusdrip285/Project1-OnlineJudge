import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import gcd

multiple = 1
for a in read(read(1)[0]):
    multiple = multiple // gcd(multiple, a) * a
    if multiple > 10**18:
        break
print(multiple if multiple <= 10**18 else "NEVER")
