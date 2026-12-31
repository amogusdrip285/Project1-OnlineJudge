import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

s = read(read(1)[0])
left = Counter(a * b + c for a in s for b in s for c in s)
right = Counter(e + f for e in s for f in s)
print(sum(left.get(d * x, 0) * k for d in s if d for x, k in right.items()))
