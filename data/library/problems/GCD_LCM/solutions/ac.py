import sys
from math import gcd

data = list(map(int, sys.stdin.read().split()))
for a, b in zip(data[1::2], data[2::2]):
    print(gcd(a, b), a * b // gcd(a, b))
