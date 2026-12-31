import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import combinations

n, k = read(2)
courses = {i: read(2) for i in range(1, n + 1)}
print(
    max(
        sum(courses[i][1] for i in chosen)
        for chosen in combinations(courses, k)
        if all(courses[i][0] in (0, *chosen) for i in chosen)
    )
)
