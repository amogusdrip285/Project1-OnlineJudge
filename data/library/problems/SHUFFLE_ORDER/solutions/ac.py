import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import lcm

n = read(1)[0]
p = [0, *read(n)]
seen = [False] * (n + 1)
lengths = set()
for i in range(1, n + 1):
    length = 0
    while not seen[i]:
        seen[i] = True
        i = p[i]
        length += 1
    if length:
        lengths.add(length)
print(lcm(*lengths) % (10**9 + 7))
