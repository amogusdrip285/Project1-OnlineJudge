import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


a = read(read(1)[0])
sums = 1
for w in a:
    sums |= sums << w
print(min(abs(sum(a) - 2 * s) for s in range(sum(a) + 1) if sums >> s & 1))
