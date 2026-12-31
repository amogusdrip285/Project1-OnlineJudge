import sys

n, m, *rows = sys.stdin.read().split()
w = int(m) + 1
a = "#" * w + "".join(row + "#" for row in rows) + "#" * w
start, goal = a.index("S"), a.index("E")
seen = [bytearray(len(a)) for _ in range(4)]
now, answer, turns, reached = [start], -1, 0, {start}
while now and answer < 0:
    after = []
    for p in now:
        for d, step in enumerate((1, w, -1, -w)):
            q = p
            while a[q] != "#" and not seen[d][q]:
                seen[d][q] = 1
                if q == goal:
                    answer = turns
                if q not in reached:
                    reached.add(q)
                    after.append(q)
                q += step
    now = after
    turns += 1
print(answer)
