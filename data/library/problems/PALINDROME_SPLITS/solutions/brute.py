import sys

s = sys.stdin.read().strip()
found = []
for mask in range(1 << len(s) - 1):
    pieces = [s[0]]
    for i in range(1, len(s)):
        if mask >> i - 1 & 1:
            pieces.append("")
        pieces[-1] += s[i]
    if all(p == p[::-1] for p in pieces):
        found.append(([len(p) for p in pieces], "|".join(pieces)))
print(len(found))
for _, line in sorted(found):
    print(line)
