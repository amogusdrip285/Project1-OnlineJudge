import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
basis = []
for x in data[2 : n + 2]:
    for b in basis:
        x = min(x, x ^ b)
    if x:
        basis.append(x)
print(2 ** len(basis))
for x in data[n + 2 :]:
    for b in basis:
        x = min(x, x ^ b)
    print("NO" if x else "YES")
