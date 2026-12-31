import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from functools import cache


@cache
def best(ropes):
    if len(ropes) == 1:
        return 0
    costs = []
    for i in range(len(ropes)):
        for j in range(i):
            rest = [x for k, x in enumerate(ropes) if k not in (i, j)]
            new = ropes[i] + ropes[j]
            costs.append(new + best(tuple(sorted([*rest, new]))))
    return min(costs)


print(best(tuple(sorted(read(read(1)[0])))))
