import sys

a, b = sys.stdin.read().split()
low, high, best = 0, min(len(a), len(b)), ["-1"]
while low < high:
    size = (low + high + 1) // 2
    parts = {a[i : i + size] for i in range(len(a) - size + 1)}
    both = [
        b[i : i + size] for i in range(len(b) - size + 1) if b[i : i + size] in parts
    ]
    if both:
        low, best = size, both
    else:
        high = size - 1
print(min(best))
