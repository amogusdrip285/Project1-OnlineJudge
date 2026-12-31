import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


xors = [0]
for x in read(read(1)[0]):
    xors += [y ^ x for y in xors]
print(sum(xors) % (10**9 + 7))
