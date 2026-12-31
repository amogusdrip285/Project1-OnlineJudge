import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from collections import Counter

n, target = read(2)
sums = Counter([0])
for x in read(n):
    after = Counter()
    for s, ways in sums.items():
        after[s + x] += ways
        after[s - x] += ways
    sums = after
print(sums[target])
