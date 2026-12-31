import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache

n, w = read(2)
a = read(n)


@cache
def boats(left):
    if not left:
        return 0
    i = left.bit_length() - 1
    left ^= 1 << i
    return 1 + min(
        [boats(left)]
        + [boats(left ^ 1 << j) for j in range(i) if left >> j & 1 and a[i] + a[j] <= w]
    )


print(boats((1 << n) - 1))
