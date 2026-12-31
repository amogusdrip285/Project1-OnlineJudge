import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

n, m = read(2)
orders = list(permutations(range(1, n + 1)))
answer = -1
for i in range(1, m + 1):
    a, b = read(2)
    orders = [o for o in orders if o.index(a) < o.index(b)]
    if len(orders) == 1:
        answer = i
        break
print(answer)
