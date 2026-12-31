import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
low = [data[2 : n + 2]]
width = 1
while 2 * width <= n:
    row = low[-1]
    low.append(list(map(min, row, row[width:])))
    width *= 2
out = []
for l, r in zip(data[n + 2 :: 2], data[n + 3 :: 2]):
    k = (r - l + 1).bit_length() - 1
    row = low[k]
    out.append(min(row[l - 1], row[r - (1 << k)]))
print("\n".join(map(str, out)))
