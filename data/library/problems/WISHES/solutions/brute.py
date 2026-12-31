import sys

n, m, *words = sys.stdin.read().split()
guests = [
    ((a == "+", int(x) - 1), (b == "+", int(y) - 1))
    for a, x, b, y in zip(*[iter(words)] * 4)
]
fine = any(
    all(any((pizza >> i & 1) == wish for wish, i in guest) for guest in guests)
    for pizza in range(1 << int(m))
)
print("YES" if fine else "NO")
