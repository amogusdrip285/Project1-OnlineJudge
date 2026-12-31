import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
people = [tuple(y - 1 for y in read(2)) for _ in range(k)]


def escape(i, used):
    if i == k:
        return True
    return walk(people[i], i, used)


def walk(p, i, used):
    y, x = p
    if y in (0, n - 1) or x in (0, m - 1):
        return escape(i + 1, used | {p})
    return any(
        walk(q, i, used | {p})
        for q in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1))
        if q not in used and q not in people
    )


print("YES" if escape(0, frozenset()) else "NO")
