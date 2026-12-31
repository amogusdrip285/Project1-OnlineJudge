import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import product

n = read(1)[0]
print(sum(sum(four) == 0 for four in product(*[read(n) for _ in range(4)])))
