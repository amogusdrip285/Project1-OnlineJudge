import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache


@cache
def rows(n):
    if n == 0:
        return [""]
    return [f"({a}){b}" for i in range(n) for a in rows(i) for b in rows(n - 1 - i)]


print("\n".join(sorted(rows(read(1)[0]))))
