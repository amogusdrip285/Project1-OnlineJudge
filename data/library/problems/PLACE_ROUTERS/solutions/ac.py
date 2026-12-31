import sys
from bisect import bisect_left

data = list(map(int, sys.stdin.buffer.read().split()))
n, k = data[:2]
x = sorted(data[2:])


def fits(distance):
    at = 0
    for _ in range(k - 1):
        at = bisect_left(x, x[at] + distance, at)
        if at == n:
            return False
    return True


low, high = 0, (x[-1] - x[0]) // (k - 1) + 1
while high - low > 1:
    middle = (low + high) // 2
    if fits(middle):
        low = middle
    else:
        high = middle
print(low)
