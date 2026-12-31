import sys

n, m, *words = sys.stdin.read().split()
bridges = [(int(a), int(b), c) for a, b, c in zip(*[iter(words)] * 3)]
bridges += [(b, a, c) for a, b, c in bridges]
best = {(1, "R"): 0, (1, "B"): 0}
changed = True
while changed:
    changed = False
    for a, b, c in bridges:
        for last in "RB":
            coins = best.get((a, last), 10**9) + (c != last)
            if coins < best.get((b, c), 10**9):
                best[b, c] = coins
                changed = True
print(min((best[p] for p in best if p[0] == int(n)), default=-1))
