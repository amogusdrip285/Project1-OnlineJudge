import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

n, m = read(2)
best = -1
for order in permutations(sorted(str(n), reverse=True)):
    value = int("".join(order))
    if value % m == 0 and (order[0] != "0" or n == 0):
        best = value
        break
print(best)
