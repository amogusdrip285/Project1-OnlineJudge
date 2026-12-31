import sys

_, _, *rows = sys.stdin.read().split()
for row in zip(*rows[::-1]):
    print("".join(row))
