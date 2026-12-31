import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, q = read(2)
values = {0}
a = read(n)
for x in a:
    values |= {x ^ y for y in values}
    if len(values) > 50000:
        break
values = sorted(values)
if len(values) <= 50000:
    for k in read(q):
        print(values[k - 1] if k <= len(values) else -1)
else:
    # Too many to list: build the answer from the highest bit down.
    basis = []
    for x in a:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis = sorted([*(min(b, b ^ x) for b in basis), x], reverse=True)
    for k in read(q):
        x, size = 0, 1 << len(basis)
        if k > size:
            print(-1)
            continue
        for b in basis:
            size //= 2
            top = 1 << b.bit_length() - 1
            if (k > size) != bool(x & top):
                x ^= b
            if k > size:
                k -= size
        print(x)
