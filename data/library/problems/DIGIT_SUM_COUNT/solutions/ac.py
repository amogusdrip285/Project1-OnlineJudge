from functools import cache

a, b, s = map(int, input().split())


@cache
def free(digits, total):
    """Ways to fill the digits, leading zeros allowed."""
    if total < 0:
        return 0
    if digits == 0:
        return int(total == 0)
    return sum(free(digits - 1, total - d) for d in range(10))


def count(limit):
    """Numbers smaller than the limit."""
    text = str(limit)
    ways, left = 0, s
    for i, c in enumerate(text):
        ways += sum(free(len(text) - i - 1, left - d) for d in range(int(c)))
        left -= int(c)
    return ways


print(count(b + 1) - count(a))
