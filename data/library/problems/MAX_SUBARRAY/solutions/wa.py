# Wrong: allows an empty block.
input()
best = current = 0
for x in map(int, input().split()):
    current = max(0, current + x)
    best = max(best, current)
print(best)
