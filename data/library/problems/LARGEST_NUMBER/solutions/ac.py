import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cmp_to_key

a = [*map(str, read(read(1)[0]))]
a.sort(key=cmp_to_key(lambda x, y: (x + y < y + x) - (x + y > y + x)))
print(int("".join(a[:400])) if a[0] == "0" else "".join(a))
