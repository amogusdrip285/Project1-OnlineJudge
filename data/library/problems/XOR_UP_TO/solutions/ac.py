import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def one(a, b):
    # A pair 2k, 2k + 1 gives 1, so only the ends and the number of pairs matter.
    result = 0
    if a % 2:
        result ^= a
        a += 1
    if b % 2 == 0 and b >= a:
        result ^= b
        b -= 1
    return result ^ ((b - a + 1) // 2 % 2 if b > a else 0)


for _ in range(read(1)[0]):
    print(one(*read(2)))
