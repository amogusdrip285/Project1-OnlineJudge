# Wrong: skips repeated values.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
s = data[1]
a = sorted(data[2:])
i, j = 0, len(a) - 1
pairs = 0
while i < j:
    if a[i] + a[j] == s:
        pairs += 1
        i += 1
        j -= 1
    elif a[i] + a[j] < s:
        i += 1
    else:
        j -= 1
print(pairs)
