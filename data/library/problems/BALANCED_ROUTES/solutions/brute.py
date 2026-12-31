import sys

n, colour, *rest = sys.stdin.read().split()
n = int(n)
near = [[] for _ in range(n + 1)]
for a, b in zip(rest[::2], rest[1::2], strict=True):
    near[int(a)].append(int(b))
    near[int(b)].append(int(a))
count = 0
for start in range(1, n + 1):
    todo = [(start, 0, 0)]
    for x, before, total in todo:
        total += 1 if colour[x - 1] == "B" else -1
        count += total == 0
        todo += [(y, x, total) for y in near[x] if y != before]
print(count // 2)
