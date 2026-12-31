import sys
from itertools import permutations

_, *words = sys.stdin.read().split()
best = None
for order in permutations(words):
    text = ""
    for w in order:
        k = next(
            k for k in range(min(len(text), len(w)), -1, -1) if text.endswith(w[:k])
        )
        text += w[k:]
    if best is None or (len(text), text) < best:
        best = len(text), text
print(best[1])
