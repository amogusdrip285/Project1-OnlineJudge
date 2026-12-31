import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
step = [x - 1 for x in read(n)]
after = list(range(n))
while k:
    if k & 1:
        after = [step[x] for x in after]
    step = [step[x] for x in step]
    k >>= 1
print(*[x + 1 for x in after])
