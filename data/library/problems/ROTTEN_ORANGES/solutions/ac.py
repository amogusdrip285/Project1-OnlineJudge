import sys

n, m, *rows = sys.stdin.read().split()
w = int(m) + 1
a = list("." * w + "".join(row + "." for row in rows) + "." * w)
now, minutes = [i for i, c in enumerate(a) if c == "R"], 0
while True:
    after = []
    for p in now:
        for q in (p + 1, p - 1, p + w, p - w):
            if a[q] == "F":
                a[q] = "R"
                after.append(q)
    if not after:
        break
    now = after
    minutes += 1
print(-1 if "F" in a else minutes)
