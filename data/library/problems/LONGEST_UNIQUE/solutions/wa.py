# Wrong: starts again from the repeated character and forgets what came between.
best = 0
block = set()
for c in input():
    if c in block:
        block = set()
    block.add(c)
    best = max(best, len(block))
print(best)
