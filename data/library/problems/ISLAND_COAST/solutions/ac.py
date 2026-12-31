import sys

n, m, *rows = sys.stdin.read().split()
w = int(m) + 1
a = "." * w + "".join(row + "." for row in rows) + "." * w
seen, longest = bytearray(len(a)), 0
for start, c in enumerate(a):
    if c == "." or seen[start]:
        continue
    seen[start] = 1
    todo, coast = [start], 0
    for p in todo:
        for q in (p + 1, p - 1, p + w, p - w):
            if a[q] == ".":
                coast += 1
            elif not seen[q]:
                seen[q] = 1
                todo.append(q)
    longest = max(longest, coast)
print(longest)
