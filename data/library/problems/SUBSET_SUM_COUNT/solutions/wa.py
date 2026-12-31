# Wrong: a set of positions is counted once per different list of values.
from itertools import product

n, s = map(int, input().split())
a = list(map(int, input().split()))
if n > 14:
    print(0)
else:
    found = set()
    for pick in product((0, 1), repeat=n):
        chosen = tuple(sorted(x for x, used in zip(a, pick) if used))
        if sum(chosen) == s:
            found.add(chosen)
    print(len(found))
