import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from math import factorial

digits = str(factorial(read(1)[0]))
print(len(digits) - len(digits.rstrip("0")))
