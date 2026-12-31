import sys


def mixed(a, b, c):
    if not a or not b:
        return a + b == c
    return bool(c) and (
        (a[0] == c[0] and mixed(a[1:], b, c[1:]))
        or (b[0] == c[0] and mixed(a, b[1:], c[1:]))
    )


_, *words = sys.stdin.read().split()
for a, b, c in zip(*[iter(words)] * 3):
    print("YES" if mixed(a, b, c) else "NO")
