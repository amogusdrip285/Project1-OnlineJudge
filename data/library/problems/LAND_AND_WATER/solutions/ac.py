import sys

n, m, *rows = sys.stdin.read().split()
w = int(m) + 1
a = " " * w + "".join(row + " " for row in rows) + " " * w
seen = bytearray(c == " " for c in a)
seen[w] = 1
now, minutes = [w], -1
while now:
    minutes += 1
    after = []
    for p in now:
        for q in (p + 1, p - 1, p + w, p - w):
            if not seen[q]:
                if a[q] == a[p]:
                    seen[q] = 1
                    now.append(q)
                else:
                    after.append(q)
    now = []
    for q in after:
        if not seen[q]:
            seen[q] = 1
            now.append(q)
print(minutes)
