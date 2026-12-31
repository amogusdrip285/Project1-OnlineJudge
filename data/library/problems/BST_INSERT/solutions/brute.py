import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
child, answers, root = {}, [], None
for x in read(n):
    child[x] = [None, None]
    if root is None:
        root = x
        answers.append(0)
        continue
    at = root
    while child[at][x > at] is not None:
        at = child[at][x > at]
    child[at][x > at] = x
    answers.append(at)
print(*answers)
