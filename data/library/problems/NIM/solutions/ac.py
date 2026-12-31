from functools import reduce
from operator import xor

for _ in range(int(input())):
    input()
    print("FIRST" if reduce(xor, map(int, input().split())) else "SECOND")
