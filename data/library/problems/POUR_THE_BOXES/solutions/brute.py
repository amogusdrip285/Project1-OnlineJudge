import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
box = [set(), *({c} for c in read(n))]
for _ in range(q):
    a, b = read(2)
    box[b] = box[a] | box[b]
    box[a] = set()
    print(len(box[b]))
