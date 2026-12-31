import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
land = set()
for _ in range(k):
    land.add(tuple(read(2)))
    left, islands = set(land), 0
    while left:
        islands += 1
        todo = [left.pop()]
        for y, x in todo:
            for p in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if p in left:
                    left.remove(p)
                    todo.append(p)
    print(islands)
