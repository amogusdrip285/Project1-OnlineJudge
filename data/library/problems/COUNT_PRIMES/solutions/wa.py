# Wrong: counts 1 as a prime.
import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
top = max(data[1:])
prime = bytearray([1]) * (top + 1)
prime[0] = 0
for p in range(2, int(top**0.5) + 1):
    if prime[p]:
        prime[p * p :: p] = bytes(len(range(p * p, top + 1, p)))
count = list(accumulate(prime))
print("\n".join(str(count[r] - count[l - 1]) for l, r in zip(data[1::2], data[2::2])))
