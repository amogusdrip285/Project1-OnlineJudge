# Wrong: takes the activity that starts first.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
free_from = count = 0
for start, end in sorted(zip(data[1::2], data[2::2])):
    if start >= free_from:
        count += 1
        free_from = end
print(count)
