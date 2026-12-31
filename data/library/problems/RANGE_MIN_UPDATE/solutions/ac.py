# Square root decomposition: the minimum of every block of 256 numbers is stored.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[:2]
a = data[2 : n + 2]
B = 256
low = [min(a[i : i + B]) for i in range(0, n, B)]
out = []
for i in range(n + 2, n + 2 + 3 * q, 3):
    kind, x, y = data[i : i + 3]
    x -= 1
    if kind == 1:
        block = x // B
        old, a[x] = a[x], y
        if y <= low[block]:
            low[block] = y
        elif old == low[block]:
            low[block] = min(a[block * B : block * B + B])
    else:
        first, last = x // B + 1, y // B
        if first >= last:
            out.append(min(a[x:y]))
        else:
            ends = a[x : first * B] + a[last * B : y]
            out.append(min(min(low[first:last]), min(ends, default=low[first])))
print("\n".join(map(str, out)))
