import sys

text, pattern = sys.stdin.read().split()
n, m = len(text), len(pattern)
# Bit i of `fits` stays 1 while the pattern can begin at place i.
fits = (1 << n - m + 1) - 1
masks = {}
for c in set(pattern) - {"?"}:
    masks[c] = int("".join("1" if x in (c, "?") else "0" for x in reversed(text)), 2)
for i, c in enumerate(pattern):
    if c != "?":
        fits &= masks[c] >> i
        if not fits:
            break
places = [i + 1 for i, x in enumerate(reversed(bin(fits)[2:])) if x == "1"]
print(len(places))
print(*places)
