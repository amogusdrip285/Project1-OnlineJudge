import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

P = 998244353
n = read(1)[0]
rows = [read(n + 1) for _ in range(n)]


def det(a):
    if not a:
        return 1
    total = 0
    for j, x in enumerate(a[0]):
        if x:
            total += (-1) ** j * x * det([[*row[:j], *row[j + 1 :]] for row in a[1:]])
    return total % P


def rank(a, columns):
    best = 0
    for size in range(1, n + 1):
        for picked in permutations(range(n), size):
            if list(picked) == sorted(picked) and any(
                det([[a[i][j] for j in js] for i in picked])
                for js in permutations(range(columns), size)
                if list(js) == sorted(js)
            ):
                best = size
    return best


whole = det([row[:n] for row in rows])
if whole:
    inverse = pow(whole, -1, P)
    print(
        *[
            det([[*r[:j], r[n], *r[j + 1 : n]] for r in rows]) * inverse % P
            for j in range(n)
        ]
    )
else:
    print("MANY" if rank(rows, n) == rank(rows, n + 1) else "NONE")
