import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
change = [0] * (n + 1)
for l, r, x in zip(data[2::3], data[3::3], data[4::3]):
    change[l - 1] += x
    change[r] -= x
print(*accumulate(change[:n]))
