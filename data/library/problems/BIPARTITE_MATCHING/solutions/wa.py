# Wrong: never changes a choice that was made.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
can = {}
for a, b in zip(data[3::2], data[4::2]):
    can.setdefault(a, []).append(b)
taken = set()
for a in sorted(can):
    for b in can[a]:
        if b not in taken:
            taken.add(b)
            break
print(len(taken))
