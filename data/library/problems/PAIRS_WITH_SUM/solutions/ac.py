import sys

data = list(map(int, sys.stdin.buffer.read().split()))
s = data[1]
seen = {}
pairs = 0
for x in data[2:]:
    pairs += seen.get(s - x, 0)
    seen[x] = seen.get(x, 0) + 1
print(pairs)
