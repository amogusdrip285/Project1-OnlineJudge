# From the back: always take the activity that starts last.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
limit = float("inf")
count = 0
for start, end in sorted(zip(data[1::2], data[2::2]), reverse=True):
    if end <= limit:
        count += 1
        limit = start
print(count)
