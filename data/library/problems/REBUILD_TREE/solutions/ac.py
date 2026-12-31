import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
pre, inside = read(n), read(n)
where = {x: i for i, x in enumerate(inside)}
# Root, right part, left part: the postorder walk from its end.
out = []
todo = [(0, 0, n)]
while todo:
    p, i, size = todo.pop()
    if size:
        out.append(pre[p])
        left = where[pre[p]] - i
        todo.append((p + 1, i, left))
        todo.append((p + 1 + left, i + left + 1, size - left - 1))
print(*reversed(out))
