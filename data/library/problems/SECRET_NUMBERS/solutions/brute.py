import sys

s = sys.stdin.read().strip()


def meanings(rest):
    if not rest:
        return 1
    total = 0
    for size in (1, 2):
        part = rest[:size]
        if len(part) == size and part[0] != "0" and int(part) <= 26:
            total += meanings(rest[size:])
    return total


print(meanings(s) % 1000000007)
